# 有限分离点给出导数准确的活动坐标

**原格研究推导，待复核。** C183 用 [C182](gain.md#结论) 的窗口，$Z=Z_t^0$ 为完整表，$Z_\parallel=\Pi Z$。$S_{\rm bot}$、$S_{\rm hi}$ 分别为非磁三次正底的轨道线之和及三次激发，$P_{\rm x}=P_{\rm bot}+P_{\rm hi}$。$w$ 为完整速度包络加指数尾，$a=|e_i|$，$t_i$ 是当前报告时刻。下文 $\mathrm{tail}$ 为原轴及访问端的指数尾，可包含 C141 的尾。$|s-t_i|$ 有界时估计均用 $a$。

## 结论

存在有限固定分离图的线性读数 $L$，以及一份在基点邻域全纯的 $S_{\rm bot}$ 值函数
$$
     h(Z)=\left(L\mathcal V(Z_\parallel)|_{S_{\rm bot}}\right)^{-1}
                                L Z,\qquad L\Pi=0 ,
$$
$\mathcal V$ 是[折回后的同表插入](../extended/flow.md#不改原表的另一种时间读法)。逆中的系数可读整份中性带权表。对每个固定充分小 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
      |P_{\rm hi}e_i|&\le C a^2,\qquad
              |P_{\rm hi} V(t)|\le C a w(t)+\mathrm{tail},\\
      |h(Z_{t_i}^0)-e_i|&\le C_\epsilon a^{2-\epsilon},\\
          \frac{d}{dt}h(Z_t^0)&=P_{\rm x} V(t)+
                                          O(a w(t))+\mathrm{tail}.
 \end{aligned}}                                                     \tag{1}
$$
末式沿连续时间几乎处处成立。取任意固定 $0<\delta<1$，若只要求第二行严格超一次，可直接在 C182 给出的余量内取某个 $\delta>0$ 使之为 $O(a^{1+\delta})$。下游的相对计算只用这一较弱版本。

## 先去掉激发

在 [C132 的低层检测](excited.md#在低层图外读取有界插入) 中，$J_3(t)|_{\rm bot}=O(a)$。确实这份行把三次正底配磁词送往低于三的能层，由 [C168 (3)](normal.md#结论)，每个异荷输出均为 $O(a)$。使用有限行 $\ell_t$ 时先以低层反射的各纯荷配对，再乘有限模板 Gram 的逆。所有可能的低层输出均非输入荷，因为该荷底能为三。故即使另有有界的低层磁图，估计亦保留。由 C132 (1) 有 $|P_{\rm hi}e_i|\le C a^2$。也可在 [C134 (6)](matching.md#一份只读真实表的有限方程) 用相同上盖。

速度用[真实激发方程 (1)](../extended/excitation.md#结论)。其中的偏移非中性距离由 [C175 (2)](norm.md#结论) 在所需带权间距为 $O(a)$。这只涉及普通带和低层检测，故给出 (1) 首行的另一个估计。

## 标号定在中性表

按[基点单槽商 (3)](../extended/base.md#非磁槽的商)及[正底场单射](../witness/injective.md#结论)，可以在有限个含一枚非磁三次点的词中选实线性组合 $L$，使 $L\mathcal U(Z_Q)|_{S_{\rm bot}}$ 可逆且 $L\Pi=0$。在基点 $\mathcal U=\mathcal V$，故所写逆矩阵在共同小球上存在。所有表范数预留有限份正间距，计算 $L\mathcal V$ 时固定输出大于输入的间距即可。按 [C181 (1)](precision.md#结论)，
$$
             L Z_{t_i}^0=L\mathcal V(Z_\parallel)e_i+
                                              O_\epsilon(a^{2-\epsilon}).
$$
将其作用在 $P_{\rm hi}e_i$ 的项略去，便得第二行。这个计算也可只用 C182 取严格较低精度。

对分离图及整份带权表使用[真实表的时间变化 (2)](../extended/flow.md#结论)，有
$$
                    Z'=\mathcal V(Z)V+O(w^2).
$$
$LZ=O(a)$，逆矩阵的导数为 $O(w)$，而将 $\mathcal V(Z)$ 换成 $\mathcal V(Z_\parallel)$ 的费用为 $O(a)$。后者在磁输入上输出中性，故被 $L$ 精确消去。其余在正底分量上被左逆归一为恒等，激发只付第一行的费用。$w=o(a^2)$ 时 $w^2$ 可吸收，因而有 (1) 末式。这里使用的是活动坐标本身的解析读法，没有对近二次的位置误差求差。
