# 两个区间增量的通量比较

**研究推导，待复核。** 沿用[三腿读数远反射](remote.md)的三维、固定有限 $N\ge2$、周期磁化率端点 $\beta_*$、$p,\delta,Q_u$ 及 $q_p$。先取热力学极限。记 $L=-\Delta_{\rm lat}$。取实光滑径向函数 $\chi$，在单位球内为 $1/2$，半径二外为零，令
$$
       w_R=L[\chi(\cdot/R)],\qquad
       D_p(f,g)=V(p,f)V(p,g)
                         -\tfrac12\langle z_p^2\bar z_f\bar z_g\rangle .
$$
令 $F(R),E_R$ 为[前缀比较](prefix.md#结论)中的磁通量和 Laplace 误差，允许减小轴向间隙常数。特别 $F(R)$ 不增、非负，$\sum_{j\ge1}E_{2^j}^2<\infty$。对闭区间的二进端点记
$$
         \mathcal E(r,s)=F(r)-F(s)+E_r^2+E_s^2,\qquad r\le s .
$$

## 结论

对二进 $s\ge r\ge128u$，
$$
   \boxed{\quad
       |D_p(\delta,w_s-w_r)|
             \le C\sqrt{q_p(\delta)^2+u/r}\,
                        \sqrt{\mathcal E(r,s)} .
          \quad}                                                    \tag{1}
$$
左边也可用 $q_p$ 的内积
$V(p,\delta)V(p,w_s-w_r)+D_p(\delta,w_s-w_r)$。单独的二点自有
$$
                    |V(p,w_s-w_r)|\le C\sqrt{\mathcal E(r,s)} .     \tag{2}
$$
其中 $q_p$ 的规范可写为 $q_p(\delta)^2=D_p(\delta,\delta)+V(p,\delta)^2$。特别取 $\delta=w_b-w_a$，$p$ 支在 $Q_{a/100}$ 内，$u=3b$，$a\le b$ 二进，$r\ge384 b$。则
$$
 \boxed{\quad
   |D_p(w_b-w_a,w_s-w_r)|
       \le C\sqrt{D_p(w_b-w_a,w_b-w_a)+\mathcal E(a,b)+b/r}\,
                                 \sqrt{\mathcal E(r,s)} .
        \quad}                                                      \tag{3}
$$
这里使用 (2) 时可减小 $p$ 的支撑半径至 $a/128$，或者在单纯二点的证明中将 $128$ 改为 $100$。$w_R$ 的总绝对权是 $O(R)$，支在 $R$ 级环上，故 $V(p,|\delta|)\lesssim 1$。

## 证明

令 $U=z_p^2\bar z_\delta$，$B=(q_p(\delta)^2+u/r)^{1/2}$。由[远反射 (1)](remote.md#结论)，在距原点 $l\ge r/8$ 的六张整面上，$U$ 的反射范数至多 $C B/\sqrt l$。对 $U=z_p$ 可取 $B=1$，直接用红外二点，最大允许支撑半径 $r/100$ 也足够。令 $M(y)=\langle U\bar z_y\rangle$，$M^+$ 为第一坐标的偶部。对 $|y|\asymp t$，$|y|\ge0.9 r$，按最大坐标在两簇间取面，得
$$
             |M(y)|\lesssim B/t,\qquad
                |\Delta_{\rm lat}M(y)|\lesssim e_t B/t^3
$$
及普通格步差 $O(B/t^2)$、二阶格步差 $O(B/t^3)$，其中 $e_t$ 为 $E_t$ 中的原始单壳量。与[端点函数的 Laplace](prefix.md#端点函数的-laplace)相同，只需两端反射 Cauchy 及转移谱。

对 $R=r,s$ 令
$$
         \Phi(R)=\frac1R\sum_{y\in\mathbb Z^2}
                             [M^+(R,y)-M^+(2R,y)] .
$$
按[球壳和通量的比较](prefix.md#球壳和横向零动量的精确比较)，
$$
                    |\langle U\bar z_{w_R}\rangle-\Phi(R)|
                                                  \lesssim B E_R .
$$
此处直接用 $\chi$ 的格点 Laplace，不用牛顿势的离散化误差。差势是 $\chi(\cdot/R)-P_R$，$P_R$ 为所引文的厚度 $O(R)$ 条带势，在半径 $R$ 内同为 $1/2$。故 $t\ge R$ 壳上差势的一次范数至多 $C R t^2$，分部后费用至多 $C B(R/t)e_t$。径向截断误差同该文。

以 $U$ 的第一坐标偶部和 $z_0$ 构造[通量正矩阵](prefix.md#利用通量的正矩阵)。其第一个对角在 $r$ 至多为 $C B^2$，第二个对角是 $F$。第一项上界只用 $r/2$ 及更远的反射范数，因而 $B$ 可含当前 $r$ 的比值。两个矩阵之差半正定，所以
$$
                   |\Phi(r)-\Phi(s)|\le C B\sqrt{F(r)-F(s)} .
$$
这给 (2) 以及 $|\langle z_p^2\bar z_\delta(\bar z_{w_s}-\bar z_{w_r})\rangle|\le C B\sqrt{\mathcal E(r,s)}$。再用 $|V(p,\delta)|\le q_p(\delta)$ 即得 (1) 和 (3)。

## 相邻层的输入

对 $p$ 支于 $Q_{R/100}$，
$$
             q_p(w_{2R}-w_R)^2\lesssim d_R+e_R^2 .
$$
把 $\chi(\cdot/(2R))-\chi(\cdot/R)$ 的势先分到六个坐标方向的开半空间，保留正比例间隙，再作格点 Laplace。每片的 $V(p,\cdot)$ 是 $O(e_R)$，由反射二点。两份相同片的双根矩由[同侧两个 Laplace](../arrival/side.md#结论)为 $O(e_R^2+d_R)$。用半范数的三角不等式合并即可。故 (3) 的短区间费用可用固定个相邻层的已知量控制。长区间的总和还需处理 (3) 的 $b/r$ 项及不同层级之间的累积。
