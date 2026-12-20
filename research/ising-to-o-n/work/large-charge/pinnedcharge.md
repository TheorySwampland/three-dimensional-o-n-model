# 荷二正边界响应与整批低能荷的削边预算

**研究稿，待复核。** 三维最近邻铁磁 XY，取 $\beta=\beta_\chi$。写 $z_x=e^{\mathrm i\theta_x}$，$Q_s=[-s,s]^3\cap\mathbb Z^3$。在全格零场自由极限取
$$
 X_s=\sum_{x\in Q_s}\langle z_x\bar z_0\rangle,\qquad
 \mathcal K_s=\sum_{x\in Q_s}\langle z_x^2\bar z_0^2\rangle .
$$
下文允许任一固定的 $\varepsilon,\tau\in(0,1/2)$ 满足
$X_s\le C_0 s^{2-\varepsilon}$、$\mathcal K_s\le C_0s^{1-2\tau}$。由[普通二点严格幂](magneticpower.md)和[荷二严格幂](chargedrop.md)，这样的数无条件存在。常数只依赖固定模型和上述幂界。

## 正边界

令 $+$ 表示盒外全部固定成零角，记
$$
 W_k=\langle\cos\theta_0\rangle_{Q_k}^+,\qquad
 U_k=\langle\cos(\theta_0+\theta_{e_1})\rangle_{Q_k}^+ .
$$
令 $\mathcal T_r$ 为横截面 $[-4r,4r]^2$、自由侧壁、长度 $2r+2$ 的双固定端相对角曲率。取 $k\ge16$、$r=\lfloor k/8\rfloor$。存在固定 $a\ge1$，使
$$
 \boxed{\quad U_k\le C\min\left\{
   (1+\mathcal T_r)\frac{X_k}{k^3},
   (1+\mathcal T_r)^a\sqrt{\frac{\mathcal K_k}{k^3}}
                  \right\} .\quad}                                    \tag{1}
$$
第二项在荷二融合很弱时有用。特别是它只查一个较小半径的刚度。

第一项由[两同号荷上界](harmonic.md) $U_k\le W_{k-1}^2$、正边界随盒增大不增和[一臂估计 (3)](arm.md)直接得到，因 $5r\le k-1$。证明第二项。取 $D=Q_{4r+1}$，$S=Q_r$，$A=D\setminus Q_{4r}$。在 $D$ 的自由律 $\nu$ 中将 $A$ 固定到零角，记所得律为 $\nu^+$。由 Ginibre 对每个 $y\in S$ 有
$$
 U_k\le\mathbb E_{\nu^+}\cos(\theta_y+\theta_{y+e_1})
       \le C\,\mathbb E_{\nu^+}\cos(2\theta_y).
$$
事实上 $Q_{4r}\subset y+Q_k$，把外部更多点锁到同一幽灵点只会增加两同号荷的读数。第二步将 $A$ 缩成一个自由公共点 $o$，在 $2y-2o$ 上用[有界电荷换位 (3)](../embedding/energy.md)把一腿移到 $y+e_1$，所用边强为固定的 $\beta_\chi$。对 $y$ 平均，设 $F=|S|^{-1}\sum_{y\in S}z_y^2$，得到 $U_k\le C\,\mathbb E_{\nu^+}|F|$。

记 $p_A$ 是 $\nu$ 下相对乘积 Haar 的密度。由 Bayes 公式，$S$ 上 $\nu^+$ 相对于 $\nu$ 的密度在任意角构形 $s$ 的值为
$$
 \frac{p_A(\mathbf0\mid S=s)}{p_A(\mathbf0)}
 \le\frac{p_A(\mathbf0\mid S=\mathbf0)}
          {p_A(\mathbf0\mid S=\boldsymbol{\pi/2})}
 \le\exp(C\mathcal T_r).
$$
第一步在分子用[全对齐比较 (3)](../ising-ii/annulus/twist.md)于积 Fejér 核后取连续密度极限，在分母用同文的正交钉扎比较 (7)，详见[内区比较 (3)](integrate.md)。旋转不变性使右边密度比等于两个全固定角的配分比。其对数由[端角乘积](../lee/phase/angle.md)至多为曲率的 $2\log 2$ 倍，后者由[六面压缩 (3)](../os/vector/twist.md)至多是 $6\mathcal T_r$。

取 $p=\lceil1+\mathcal T_r\rceil$，只对 $|F|^{2p}$ 付一次密度上界。由[荷二任意阶矩 (2)](hardycharge.md)在自由子图上的版本，
$$
 \mathbb E_{\nu^+}|F|
 \le e^{C\mathcal T_r/(2p)} \|F\|_{L^{2p}(\nu)}
 \le C p^a\sqrt{\mathcal K_r/|S|}.
$$
因 $r\asymp k$，(1) 得证。没有对钉扎律直接采用自由态矩界。

## 保持原柱曲率及低荷谱

设 $T=\mathcal T_R=\max_{1\le j\le R}\mathcal T_j$，$R$ 充分大。取 $k=\lfloor R/4\rfloor$，$r=\lfloor k/8\rfloor$，$n=2\lfloor R/2\rfloor$，$L=2R+2$，$b_0=\lfloor(L-n)/2\rfloor$，$I=[b_0,b_0+n]\times[-4R,4R]^2$。采用[分批减弱](adaptive.md)的正场量
$$
 M(h)=\langle\cos\theta_0\rangle_h,\qquad
 \xi(h)^2=\frac{\sum_x x_1^2\langle\sin\theta_0\sin\theta_x\rangle_h}
                       {2M(h)/h},\qquad
 N=\max\{1,\sup_{1\le R^3 h M(h)\le\max(1,T^3)}h M(h)\xi(h)^3\},
 \qquad H=\max(1,T/N).
$$
正场量在全格自由穷竭极限取值。定义每步容许量
$$
 \mathscr D_R=\max\left\{R^\varepsilon H^{4-\varepsilon},
        \frac{T}{(1+\mathcal T_r)^a}
                        \sqrt{\frac{R}{\mathcal K_R}}\right\}.
$$
则对 $0\le\Delta_e\le\beta_\chi$ 有以下两项结论。

* 在原柱只削弱两端都在 $I$ 内的边，位置任意。若 $\sum_{e\subset I}\Delta_e\le cR\mathscr D_R$，则
$$
                  \mathcal T_R(\beta_\chi-\Delta)\ge T/2 .             \tag{2}
$$
* 对一层横边和通向下一层的时间边指定减量，每步重复，$J_e=\beta_\chi-\Delta_e$。若 $\sum_{e\ {\rm 每步}}\Delta_e\le c'\mathscr D_R$，则对相应的真实传递核，横边两层各计半权，有
$$
       R\log\frac{\lambda_0(J)}{\lambda_q(J)}\le Cq
                       \qquad(1\le q\le\lfloor T\rfloor).              \tag{3}
$$

证明第一项预算时，置 $b=\lceil R/H\rceil$，由 $X_b/b^2\le C_0 b^{-\varepsilon}$ 知
$H^4/(X_b/b^2)\gtrsim R^\varepsilon H^{4-\varepsilon}$，故[分批减弱 (2)](adaptive.md)适用。对于第二项预算，在削弱途中用[逐边相位导数 (1)](harmonic.md)，两标签取速度 $1,0$。每条被改边两端到固定端面的距离都大于 $k$，补齐盒子并在盒外全固定，得导数介于零与 $U_k$ 之间。因此
$$
  T-\mathcal T_R(\beta_\chi-\Delta)
   \le U_k\sum_{e\subset I}\Delta_e
   \le C(1+\mathcal T_r)^a
           \sqrt{\mathcal K_R/R^3}\sum_{e\subset I}\Delta_e .
$$
两预算取大，得 (2)。对时间重复的减量，先只在 $I$ 内作至多 $n+1$ 步，再把中段两面分别锁到相应原端，曲率只增。于是长度 $n$ 的削弱柱曲率至少为 $T/2$，按[中段切割 (2)](mark.md)的谱推论得 (3)。零边强可由正数趋零，有限图曲率连续，核在 Hilbert–Schmidt 范数下连续。这里容许直接删去整条边。

因此每步可在任意位置删除至少 $\lfloor c R^\varepsilon\rfloor$ 条边而仍有 (3)，没有正场体积有界假设。若另在一列纪录有 $1+\mathcal T_r=R^{o(1)}$，则每步可删 $R^{\tau-o(1)}$ 条。若再假设所有规范磁场子列的四点都满足 Wick 分解，则[荷二增长判据](chargecriterion.md)给 $\mathcal K_R=R^{o(1)}$，该列可删 $R^{1/2-o(1)}$ 条。不能从纪录条件推断较小半径的刚度次幂增长指数为零。

## 两个直接推论与限制

删去中段两相邻层之间的全部边会使曲率为零，因此 (2) 给出
$$
       \mathscr D_R\lesssim R,\qquad
       T\lesssim N R^{(1-\varepsilon)/(4-\varepsilon)} .
$$
另一方面，任意半径都有 $\mathcal T_s\le Cs$，由在每条时间边平摊相位并舍去非负方差得到。所以 $W_{5s}^2\lesssim s^{-\varepsilon}$。由[有限半径正场比较](entropy.md)有 $M(h)\le W_{5s}+hX_{5s}/2$，取 $s=\lceil h^{-2/(4-\varepsilon)}\rceil$，得到
$$
               M(h)\lesssim h^{\varepsilon/(4-\varepsilon)}
                             \qquad (0<h\le1).
$$
以上严格幂来自临界自由态的两个二点输入，在有序相不能照用。当前无条件保证的每步可删边数仍小于横断侧壁所需的线性边数，尚未由此排除无界纪录。
