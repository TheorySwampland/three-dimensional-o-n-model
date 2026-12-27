# 用一枚磁点的盒外差分去掉局部一访的超额条件

研究推导，待复核。沿用[真实余图两项超额](cleared.md)的三、四分量。下面是条件结果，另列出准确的内盒检验。设参考态 $\pi$ 满足

$$
 \boxed{\quad
  \text{对任意 }A>0\text{ 有固定 }k\ge1,\qquad
     E_\pi\left| E_\pi[\Delta_i^k X_0\mid s_{\partial Q_r}]\right|
                     \le C_A r^{-A}.
 \quad}                                                            \tag{P}
$$
$\Delta_i$ 为任一坐标方向的一格前差，作用在原读数上，$\partial Q_r$ 是完整内壁。其实只需一次充分大的固定 $A$。[整面预测](../../../ising-to-o-n/work/continuity/prediction.md#结论)给出的单镜比较不直接是 (P)。纯圆周有[完整外部预测 (3)](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md#完整外部预测)，这里的参考态维数为三或四，尚未证明 (P)。

## 只有普通行和的条件

选 $R,m,X,\theta$ 如[已走历史之外的真实图](cleared.md)。放大该页 $B$ 为 $R$ 的充分大固定幂，并相应缩小邻域指数使仍有 $L\ge 100B,\ u\le B^{-5}$ 和 $S\gtrsim B^{20}$。记
$$
   \mathcal F_y(C_*)=\frac1S\sum_x\int
    \mathbf1_{\{\operatorname{dist}(x,A_{\rm old})>B\}}\,
    \mathbf1_{\{\max_{v\in x+Q_{C_k R}} S'_v>C_* S\}}\,
                             H'_{y\Sigma}(x)\,d\mu ,
$$
$A_{\rm old}$ 为第一臂经过的点集，$C_k$ 充分大且固定。若 (P) 成立，则
$$
        \boxed{\quad \mathbf E D^2
          \le C C_* S^2\theta^2+C\mathcal F_y(C_*) .
          \quad}                                                   \tag{1}
$$
这把余图上还要检验的一访 $H'_{a\Sigma}(x)\lesssim mS$ 去掉了。更一般，只要有下面的 (2)，即可证明 (1)。

## 余图核的平滑

固定第一臂后，置 $h_x=K'_{xy}$。设 $\mathcal C=\{x:\operatorname{dist}(x,A_{\rm old})>B/2\}$。设 $J_i$ 为沿第 $i$ 轴一至 $R$ 步的均匀平均。写
$$
                 U=\prod_{i=1}^3\big(1-(1-J_i)^k\big).
$$
其卷积权支在 $Q_{kR}$，最大绝对值至多 $C_k R^{-3}$，总变差至多 $C_k$。要用
$$
               \sum_{x\in\mathcal C} |h_x-(Uh)_x|
                        \le C R^{-4}\sum_x h_x .                    \tag{2}
$$

取 $r=R^l,\ d=r^b$ 向上取整。先固定大的 $b$，再于 (P) 取 $A>50b$ 得到 $k$，再使 $l>k+10$，最后放大 $B$。小 $R$ 时 (2) 本身为平凡界。下文对 $\operatorname{dist}(x,A_{\rm old})>B/3$ 同时估计。把 $X_x$ 的 $k$ 阶差先在 $x+\partial Q_r$ 作内预测，记 $\Phi_x$。其绝对值及对该壁弦长和的 Lipschitz 常数至多 $C_k$，后者只需对每个壁点的有限条入射边求导。预测核在壁内只用齐次实际参数。换回参考参数只付 $C_k u r^3$。由[无改动区域的全变差 (1)](inside.md)和 (P)，
$$
               E'|\Phi_x|\le C_k d^{-40}.
$$
这里 $E'$ 为当前余图，$B$ 已取充分大，含对 $B/40$ 近域使用全变差所需的余量。

因为 $y$ 在 $x+Q_d$ 外，$\Delta_i^k h_x=2E'[\Phi_x X_y]$。用[一枚外腿的局部比较](collar.md#把外腿放回)，取该页证明中 $g$ 和 $2e$ 两项各自的上界。置 $M_x(t)=\max_{v\in x+Q_{2t}}h_v$，则
$$
            |\Delta_i^k h_x|
                \le C_k\left(r^2d^{-34} M_x(d)
                               +r^8 d^{-\zeta/2} M_x(r)\right).
$$
第二项只有 $r$ 邻域的最大值，因为误差 $2e$ 只乘真正的 $K'_{jy}$，$j$ 是小盒的直接外邻。对 $x$ 求和，$\sum M_x(t)\lesssim t^3\sum h_x$。选 $b$ 足够大，使 $r^{11}d^{-\zeta/2}\le r^{-2}$，则右侧总和至多 $C_k r^{-2}\sum h_x$。每个 $(1-J_i)^k$ 是 $\Delta_i^k$ 再卷积一张支在 $Q_{kR}$、总变差至多 $R^k$ 的表。展开 $1-U$ 即得 (2)。

## 对乘积求和

在 $\operatorname{dist}(x,A_{\rm old})>B$ 且本文 $\mathcal F_y$ 的行和门槛未超过时，由[余图换端](cleared.md#剩余部分)有
$$
      X H'_{y\Sigma}(x)\lesssim
                     C_* S H'_{ya}(x) + h_x F'_x,
      \qquad F'_x=H'_{a\Sigma}(x),\qquad a=\mathbf1_{x+Q_R}.
$$
首项已经由[六腿积分](remainder.md#三维实际纯圆周)支付。把这批点记为 $G$。由 (2)，
$$
          \sum_{x\in G} h_x F'_x\le
             C R^{-4}\sum_x h_x\,\sup_{v\in G}F'_v
                   + C_k R^{-3}\sum_z h_z
                           \sum_{x\in G\cap(z+Q_{kR})} F'_x .
$$
第一项用 $F'_v\lesssim R^3 S'_v$。第二项内和非空时，取稍大的胞 $D_*$ 含所有相应 $x+Q_R$，远离第一臂，且 $\sup_{D_*}S'_v\le C_* S$。由[局部夹逼](cleared.md#局部夹逼)和[一根弱腿 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)用于当前余图、外腿 $\Sigma$，有
$$
      \sum_{x\in G\cap(z+Q_{kR})} F'_x
           \le C_k m\sum_{t\in D_*}K'_{t\Sigma}
           \le C_k m R^3 C_* S .
$$
于是整个乘积和至多 $C C_* m S\sum_x h_x$。第一臂积分后，$\int\sum_x h_x\,d\mu=H/2\lesssim \theta S^2$。除以 $S X$ 并加上[靠近历史的代价](cleared.md#已走历史碰到大盒)，即证 (1)。本页没有控制 $\mathcal F_y$ 本身。
