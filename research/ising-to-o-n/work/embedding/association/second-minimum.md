# 二荷背景的分端增益与反向读数的共同下界

采用[二荷背景的一访泡图](second-residence.md)的三维最近邻零场铁磁 XY，先取普通自由立方盒热力学极限，固定 $\beta_\chi\le\beta\le\beta_m$。记 $o$ 为原点，$|x|=|x|_\infty$，
$$
 G(i)=c(o-i),\qquad g(r)=G(r e_1),\qquad
 X_r=\sum_{Q_r}G,\qquad A(i)=a_{2o-i},\qquad A_r=A(r e_1).
$$
记 $\mathfrak B$ 为以下二荷读数的全体逐点聚点，
$$
 B(P)=\lim \frac{c(P-y-z)}{c(2o-y-z)},\qquad
 b_B(i)=B(3o-i),\qquad Q_B(i)=B(o+i).
$$
$P$ 遍历固定有限支撑的总荷二整数表。只要求 $\min(|y|,|z|)\to\infty$，包括 $y=z$。允许在聚点的定义中逆温度也沿闭温带趋于 $\beta$。分子分母使用同一温度。对每个固定 $P$，[局部移荷](../energy.md#有界电荷的局部换位)给比值两侧的固定正常数界。以下只用逐点子列，不要求二荷背景唯一。

## 结论

有
$$
 \boxed{\qquad
    b_*(i)=\inf_{B\in\mathfrak B} b_B(i)>0,\qquad
    \sum_i A(i)b_*(i)=\infty,\qquad \sum_i G(i)b_*(i)=\infty .
 \qquad}                                                            \tag{1}
$$
相对[逐个背景的结论](second-residence.md#结论)，这里允许在**每个位置**重新选取二荷极限。尤其在[双根的势比较 (1)](../../xy-threshold/dormant/double.md#一侧给出变化下界就够)中，若平移下界是任意上述反向读数的固定正倍数，可以统一换用 $b_*$。

证明另给分端增益的局部界。对每个固定 $0<\epsilon<1$，有
$$
 \boxed{\qquad
     1\le Q_B(w)\le C_\epsilon\,\frac{X_s}{s^3 A_{\lfloor\epsilon s\rfloor}}
                    \qquad (s\ge1,\ |w|\le s,\ B\in\mathfrak B).
 \qquad}                                                            \tag{2}
$$
同一 $s$ 上只需要 $A$ 在一个内半径的单点下界。无幂律、倍增或 Wick 极限假设。

## 共同平移与次可加性

对任意固定格点 $u$，$B(\tau_u P)=B(P)$。若 $|y-z|\to\infty$，先后移动两枚远负荷，由[任意跨度的普通端](../../xy-threshold/dormant/ladder.md#结论)得到。若 $z-y$ 保持固定，用[裸荷的固定平移比 (5)](../../xy-threshold/dormant/ladder.md#没有背景的固定倍荷)的同一证明。具体地，关于共同平移的读数 $f(y)=c(P-y-z)$ 满足
$$
           c_P K(y)\le f(y)\le C_P K(y),\qquad K(y)=c(2o-2y),
$$
常数此处可依赖 $z-y$。在任一坐标上取绝对值递增方向的长度 $\lfloor\sqrt{|y|}\rfloor$ 整格段，其上 $f\le C_P K(y)$。任一固定 $q$ 阶差分由[分离解析图](../../ward/flux/chart.md#结论)至多为 $C_{P,q}|y|^{-q}$，两端均视作固定模板。取 $q>16$，因 $K(y)\gtrsim(1+|y|)^{-8}$，用段首 Newton 多项式插到 $q-1$ 阶，段内余项为 $o(K(y))$。在 $q$ 个近似等距的整点上插值，该多项式在段内的导数至多为 $C'_{P,q} K(y)/\sqrt{|y|}$，所以头两项之比趋一。逆向取倒数，有限步合成给共同平移。两种情形已覆盖所有子列。

由[分开正端时的比较](../../xy-threshold/dormant/split.md#固定端的核)及[更换一枚正端 (3)](../../xy-threshold/dormant/four.md#换一枚正端)，
$$
            Q_B(w)\ge1,\qquad Q_B(w)\le Q_B(u)+Q_B(w-u).
$$
确实 $B(i+j)^2\ge B(2i) B(2j)=1$，而在所引 (3) 中让负端 $y,z$ 远去，普通二点的固定平移比趋一，得 $B(i+j)\le B(i+u)+B(j+u)$。

## 分端的一次及两次访问

下文反复使用[带背景的实际开迹 (1)](../../switch/background.md#定理)。核为 $K_{ab}$，则从 $a$ 至 $b$ 的质量为 $K_{ab}$。对有限集 $E$，按任意非负权 $\lambda_v$ 数不同访问点。由 Cauchy–Schwarz 和一访、二访有
$$
 \left(\sum_{v\in E}\lambda_v K_{av}K_{vb}\right)^2
 \le 4 K_{ab}\sum_{u,v\in E}\lambda_u\lambda_v K_{au}K_{uv}K_{vb}.
                                                                        \tag{3}
$$
对角项也包含在内。以下都是先用有限集写矩不等式，再取自由极限和背景极限，不必假定轨迹本身有任一特定的极限。

在 $o-y$ 背景下取从 $o$ 至 $z$ 的开迹。记其核为 $L$。对固定 $u,v$ 有
$$
 \begin{aligned}
 L_{ou}&\to A(u),&
       L_{uz}/L_{oz}&\to Q_B(u),\\
 L_{uv}&\to a_{o+u-v}\le G(u-v)+G(v).
 \end{aligned}
$$
这里用到[一荷联合极限](../../xy-threshold/coherence.md#一荷的联合极限)和复 Wick 上界。固定 $0<c<\epsilon/3$，在壳 $E=\{v:c s\le |v|\le\epsilon s/3\}$ 上，$A(v)\ge A_{\lfloor\epsilon s\rfloor}$，用[位置比较](../../xy-threshold/dormant/cone.md#一个位移极限的向内锥)。在 (3) 取 $\lambda_u=1/L_{ou}$，两边除以 $L_{oz}^2$，得到
$$
 \begin{aligned}
   \left(\sum_E Q_B\right)^2
    &\le 4\sum_{v\in E}\frac{Q_B(v)}{A(v)}\sum_{u\in E} a_{o+u-v}\\
    &\le C_c\frac{X_s}{A_{\lfloor\epsilon s\rfloor}}\sum_E Q_B .
 \end{aligned}
$$
最后用了 $s^3 G(v)\lesssim_c X_s$ 及 $X_{2s}\lesssim X_s$，见[两尺度界](../../infrared/sharpness/extension.md)。

取 $c=\epsilon/32$。将 $w$ 拆为仅依赖 $\epsilon$ 个长度至多 $c s/2$ 的整步 $d$，只需将各坐标均分再取整，先设 $s$ 足够大。再把每步写成 $u+(d-u)$，令 $u$ 在 $2c s\le |u|\le 3c s$ 上均匀。两项均在 $E$，且每个点的概率都不超过 $C_\epsilon s^{-3}$。由次可加性及上式即得 (2)。有界 $s$ 用固定移荷。

## 在反向背景内取壳平均

取磁纪录 $R=2^n$，即 $X_R/R$ 不小于任何过去二进尺度的相应量。在这里只需无界的半径列且 $g(R)\gtrsim X_R/R^3$。这种纪录无界，例如由[镜面折叠下界](../../xy-threshold/mirror.md)的 $X_R/R^{4/3}\to\infty$ 及[磁纪录比较 (4)](peak.md#两个磁化率纪录之间)。令
$$
   E_i=\{j:\ R\le |i-j|\le 2R,\quad |j|\ge R/4\}.
$$
对每个 $i$ 和每一个 $B$ 同时有
$$
  \boxed{\qquad R^{-3}\sum_{j\in E_i} b_B(j)\le C b_B(i).\qquad}     \tag{4}
$$

取 $2o-y-z$ 背景，令极限核为 $K^B_{uv}=B(2o+u-v)$。其对角元为一，$K^B_{ov}=b_B(v)$。由[加一枚荷的比较 (3)](../../xy-threshold/dormant/ladder.md#比较一个增量)，从 $o-y$ 背景再加 $o-z$ 即得
$$
       K^B_{uv}
          \le a_{o+u-v}+ A(v)Q_B(u)
          \le G(u-v)+G(v)+A(v)Q_B(u).                                \tag{5}
$$
若 $|u-v|\le4R$，$|v|\ge R/4$，则末项至多为 $C X_R/R^3$。事实上取 $s=\max(R,|u|)\le17|v|$ 及 $\epsilon=1/32$ 于 (2)，用 $A(v)\le A_{\lfloor\epsilon s\rfloor}$ 和 $X_s/s^3\le C X_R/R^3$。于是 $j\in E_i$ 时有
$$
      K^B_{ij}\lesssim g(R),\qquad
      K^B_{ji}\gtrsim g(R),\qquad
      \sum_{l\in E_i}K^B_{jl}\lesssim X_R.
$$
第二式由[往返乘积](../../infrared/charged.md#证明) $K^B_{ij} K^B_{ji}\ge G(i-j)^2$ 及磁纪录的固定倍率比较。末式用 (5) 即可。最后对 $K^B$ 从 $o$ 至 $i$ 在 $E_i$ 用 (3)，取 $\lambda_j=1/K^B_{ji}$。得到
$$
       \left(\sum_{E_i} b_B\right)^2
       \le 4 b_B(i)\sum_{j\in E_i}
                   \frac{b_B(j)}{K^B_{ji}}\sum_{l\in E_i}K^B_{jl}
       \le C R^3 b_B(i)\sum_{E_i} b_B .
$$
这证明了 (4)。

## 逐点下确界

写 $D(i,j)=a_{3o-i-j}$。每个 $b_B$ 都满足[一访三角式 (2)](second-residence.md#结论)，包括温度趋于 $\beta$ 的情形，因为该交换中先送两枚负荷远，只在固定模板上用一荷联合极限。再在固定温度 $\beta$ 送辅助端 $x$ 远即可。

对 $R\le|i-j|\le2R$ 的无序对，取 $A(i)\ge A(j)$ 的定向，平手则把半径较小的放在前面。于是 $|j|\ge R/4$。若 $|j|<R/4$，则 $|i|>3R/4>|j|_1$，由位置比较 $A(i)\le A(j)$，平手也不能这样定向。记以 $i$ 为首点的所有后点为 $S_i$。对每个 $B$ 有
$$
 R^{-3}\sum_{j\in S_i}D(i,j)
  \le R^{-3}\sum_{j\in S_i}\big[b_B(i)A(j)+b_B(j)A(i)\big]
  \le C A(i)b_B(i)
$$
由 (4) 成立，故右端可取 $C A(i)b_*(i)$。对固定 $i$，左端随 $R\to\infty$ 趋零，因为 $D(i,j)\le2 A(i)A(j)$。若 $\sum A b_*<\infty$，支配收敛就给出
$$
                 R^{-3}\sum_{R\le|i-j|\le2R}D(i,j)\to0 .
$$
然而由[异根耗尽 (1)](three-shell.md#不同根的一次损失)，每个 $u$ 都有 $\sum_i D(i,i+u)\ge c_\beta$，直接对 $R\le|u|\le2R$ 求和即得矛盾。这就完成 (1)。
