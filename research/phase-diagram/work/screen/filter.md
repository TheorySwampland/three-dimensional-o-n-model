# 局部差分任意矩和两份一阶绝对预测

研究推导，待复核。用[两枚外腿](pair.md)的实际余图。把该页的二阶范数降为一阶，允许幂次任意小的损失。要点是对一份确定的系数表，可在任意固定高矩内同时利用盒内的抵消。只需[有界插入的分离解析图](../../../ising-to-o-n/work/ward/flux/chart.md#结论)，不先假设任意阶完整外壁预测。

## 一张确定的系数表

在三维参考态 $\pi$ 上设 $U_x$ 是 $x+Q_R$ 内一批一致平移的实读数，$\sup|U_x|\le M$，$R\ge1$。以 $A$ 表 $Q_R$ 的均匀概率卷积，$\mathcal D=(1-A)^k$。任给偶整数 $q\ge2$，取 $2k>3q/2$，则
$$
     \boxed{\quad
       \left\|\sum_x p_x(\mathcal D U)_x\right\|_{L^q(\pi)}
                 \le C_{q,k} M R^{3/2}\|p\|_{\ell^2}
                 \quad}                                             \tag{1}
$$
对任意实的有限系数表成立。常数不涉及读数的光滑性。允许 $U$ 随 $R$ 改变。

给一份有编号的 $q$ 元位置表 $\mathbf x$，令
$s=\max_i\min_{j\ne i}|x_i-x_j|_\infty$，重复也按不同标签算。则
$$
     \left|E_\pi\prod_i(\mathcal D U)_{x_i}\right|
                 \le C_{q,k}M^q(1+s/R)^{-2k}.                     \tag{2}
$$
$s\le C_{q,k}R$ 时直接用上确界。否则在最孤立的一枚以外，按两两间距聚组。具体在 $s$ 以下预置多于 $\binom q2$ 个连续倍率为 $L$ 的半开区间，$L$ 为足够大固定数。取一个不含任何间距的 $[b,Lb)$，将距离 $<b$ 的标签连边取分量。组径 $\le qb$，各组相距 $\ge Lb$，该孤立点单独成组。$L$ 选大以后，$s/R$ 再取大，使每一组连同其所需的 $(1+k)R$ 支撑都落入分离尺度 $Lb$ 的充分小固定倍内。其它各组将乘积作为一个有界读数。孤立点处先放 $U$，以该点的平移为自变量，在半径 $\asymp_{q,k}s$ 的复盘有任意给定格误差 $O(e^{-c_{q,k}s})$ 的有界解析图，见所引结论及[整组平移的模型依赖](../enhancement/budget.md#同时移动有限枚磁腿)。只用参考态的平移、各格轴及面对角反射。最后在孤立点作用 $\mathcal D$，每个 $1-A$ 消去常数项和一次项，$k$ 次乘积消去所有次数 $<2k$ 的 Taylor 项。故余项至多 $C_{q,k}(R/s)^{2k}$ 乘各读数上确界之积，得 (2)。

对一切 $t\ge1$，
$$
         \sum_{\mathbf x:\,s\le t}\prod_i |p_{x_i}|
                     \le C_q t^{3q/2}\|p\|_2^q.
$$
事实上按距离 $\le t$ 连边，所有分量至少两枚标签。固定其标签分组，每组先选任意两个，在距离 $\le qt$ 下对 $|p_{x_i}p_{x_j}|$ 求和至多 $C_q t^3\|p\|_2^2$。其余标签各在距第一枚 $\le qt$ 内，Cauchy 各付 $C_q t^{3/2}\|p\|_2$。分量无须都是偶数。取 $t=R,2R,\ldots$ 按倍数二分档，与 (2) 合计证明 (1)。

当 $p$ 在[余图分胞](pair.md#两个范数)的一只胞 $D$ 内，(1) 对 $E'$ 仍成立。由[完整局部比较](../approach/inside.md)可先给定 $q,k$，再使 $B$ 足够大，把该胞及所需外扩上的总变差压到 $o(r^{-3q/2})$。此时 $\sum|p_x|\lesssim r^{3/2}\|p\|_2$ 可吸收误差。$p$ 可在给定第一臂以后选。

## 降到一阶

把[两枚外腿](pair.md#两个范数)的 $P_D$ 改为
$$
    P_D^{(1)}(w)=E'\left|E'[X_w\mid S_{o+\partial Q_{3r}}]\right|.
$$
任一预给 $\epsilon>0$ 可取 $q,k$ 充分大，另取 $d=r^b$ 为 $r$ 的充分大固定幂，行和检验的 $10R$ 改成 $4d$，其余尺度按下文取。则
$$
 \boxed{\quad
 \mathbf E D_{\rm 路}^2\le C C_*\theta^2 S^2+C\mathcal F_y(C_*)+
        \frac{C R^6 r^{2\epsilon}}{SX}
         \int\sum_{D:\,D\cap G\ne\varnothing}
                 P_D^{(1)}(y)P_D^{(1)}(\Sigma_D)\,d\mu .
                         \quad}                                      \tag{3}
$$
此处 $G$ 及 $\mathcal F_y$ 用同一份 $4d$ 门槛。它只读普通行和。

对 $U=X$ 或 $U_x=2\operatorname{Re}(z_x^2\bar z_{a_x})$，取 $\|p\|_2=1$，置
$$
             T=\frac1{M R^{3/2}}\sum_{x\in D} p_x(\mathcal D U)_x .
$$
有 $\|T\|_q\lesssim 1,\ \|T\|_\infty\lesssim r^{3/2}$，且 $T$ 只读 $o+Q_{3r}$。把 $T$ 截到模 $r^\epsilon$，截后由 Markov 分隔
$|E'[T_{\rm 截}X_w]|\le r^\epsilon P_D^{(1)}(w)$。对余下部分要使 $y$ 的误差仍能按 $\sum h$ 求和，即使 $K'_{xy}$ 极小。

这里直接给出稀有项的计算。固定足够大的 $b$，取 $d=r^b$，令
$$
     M_D(w,l)=\max_{i\in o+Q_{2l}}K'_{iw}.
$$
对 $w=y,\Sigma_D$ 使用[局部外腿 (4)](../approach/collar.md#把外腿放回)的 $g$ 与 $2e$，在真实内盒 $o+Q_{3r}$ 作，$\Lambda=o+Q_d$。允许任意测试由[更新两种奇偶点](../approach/density.md#从局部耦合到任意事件)给出。对 $F=T-T_{\rm 截}$，$E'|F|\lesssim r^{-\epsilon(q-1)}$。在 $w$ 的 $\Lambda$ 外部分，
$$
  |E'[F X_{w\mathbf1_{\Lambda^c}}]|
     \le C_{q,k}\left[
          r^2 d^6 M_D(w,d)
             \left(r^{-\epsilon(q-1)}+r^{3/2}d^{-40}\right)
                   +r^{10} d^{-\zeta/2} M_D(w,2r)\right].          \tag{4}
$$
这是给定全部被动坐标后，将自由角参考的测试模上盖用于第一项，耦合误差只乘 $o+Q_{3r}$ 的紧邻权，$\zeta>0$ 固定。空间半径略变时 $M_D(w,2r)$ 仍覆盖紧邻。$\Lambda$ 内的部分至多 $C d^3 M_D(w,d) r^{-\epsilon(q-1)}$，因内点的本点普通核有共同正底。

若 $D$ 碰 $G$，在 $o+Q_{2d}$ 中 $M_D(\Sigma_D,d)\le C_*S$，因各点距该胞中的合格点至多 $4d$。这是扩大行和检验范围的用途。在这个门槛下，取 $b$ 使 $r^{10}d^{-\zeta/2}\le r^{-40}$，取 $q$ 使 $r^{-\epsilon(q-1)}\le d^{-40}$。得到两份误差上盖为
$$
       E_y(D)=d^{-25} M_D(y,d)+r^{-40}\mathcal H_D,\qquad
       E_\Sigma(D)=r^{-35} C_* S .
$$
先取 $r$ 为大于 $R$ 的充分大固定幂，$B$ 在以上全部选择以后取，特别 $B\gg d$。对 $y$ 求和时 $\sum_D M_D(y,d)\lesssim d^3 \sum_x h_x$。对 $w=y,\Sigma_D$，还有 $P_D^{(1)}(w)\lesssim r^2 M_D(w,2r)$，由[局部外腿 (4)](../approach/collar.md#把外腿放回)以预测的符号为测试直接积分，此处外端都在 $o+Q_{3r}$ 之外。于是误差交项及乘积在各胞求和、乘 $R^6$ 后由 $C C_* S\sum_x h_x$ 吸收。

最后在[逐点乘积 (5)](pair.md#两个差分同时留在胞内)把 $1-A$ 换成 $\mathcal D$，$A$ 换成 $1-\mathcal D$。后一核支在 $Q_{kR}$，各项绝对值至多 $C_kR^{-3}$，总变差至多 $C_k$。前面三项一律取绝对值，第三项也只需一份均匀窗下的 $F$ 平均及另一份 $h$ 平均。其余用 (4) 后的截断估计代替原二阶对偶，即得 (3)。

式 (3) 对固定 $\epsilon$ 只需一组固定阶次、固定多项式尺度，未令 $k$ 随格长增加。若[两枚外腿 (2)](pair.md#两个范数)的范数用本页一阶版本后有任意固定 $\delta>0$ 的增益，先选 $2\epsilon<\delta$，再使 $R^6r^{2\epsilon-\delta}\lesssim1$ 即够用。
