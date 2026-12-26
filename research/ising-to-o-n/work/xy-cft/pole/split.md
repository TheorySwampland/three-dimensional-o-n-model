# 从真二荷传到原格上裂开的两枚同号腿

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。点名代表单位正荷，$C$ 为归一磁矩，$G_{xy}=C(x-y)$，距离取最大范数。给定两枚远点 $x,x'$，它们可重合，记
$$
 U(u,v)=C(x+x'-u-v),\qquad K_u=U(u,u),\qquad
 D(u,v)=\frac{U(u,v)}{G_{xu}G_{xv}}.
$$
先给出对任意大半径的结论，后给出较大内窗所用的两尺度比较。全程在无限格上保留实际二点。

## 无条件的小窗结论

有 $c>0$，当 $R=\min(|x|,|x'|)$，$u,v\in Q_r=[-r,r]^3$，$1\le r\le R^c$ 时，
$$
 \boxed{\quad
     0\le U(u,v)\le C_* R^{-c} G_{xu}G_{x'v}.
             \quad}                                                \tag{1}
$$
这里与下文隐常数均不依赖远点之比。对非零非负有限格点权 $f,g,h$，设 $f$ 支于 $Q_r$，$g,h$ 支于 $\{|x|\ge R\}$。令 $P=G(f,g)$，$P_h=G(f,h)$，$\Lambda=\Lambda(f,g)$ 为[首参数](../source.md)，$\tau_h$ 为负槽方向 $h$ 的正测度。则
$$
 \boxed{\quad
      0\le1-\frac{\Lambda}{P}\le C_* R^{-c},\qquad
      0\le1-\frac{\tau_h(\{\Lambda\})}{P_h}\le C_* R^{-c}.
       \quad}                                                       \tag{2}
$$
$R$ 充分大时首根单重。这里先固定 $R$，即可任意选有限权，并不先过连续场。对一般直径 $o(R)$ 的内窗，尚不能由 (1) 直接得到同一结论。

## 裂腿三角和短段

有不带倍数的三角式
$$
                     D(u,v)\le D(u,w)+D(w,v).                       \tag{3}
$$
用[差方向交换 (3)](../../large-charge/dipole.md)于两份表 $x+x'-u-v,x-w$，消去共同的 $x$。从差荷 $w$ 出发，终点只能是 $u$ 或 $v$，得到
$$
          U(u,v)G_{xw}\le U(w,v)G_{xu}+U(u,w)G_{xv}.
$$
即使 $x\ne x'$，两分母都取同一个锚点 $x$。这避免逐段累积常数。对最近邻 $u,v$，由[有界电荷的局部换位 (3)](../../embedding/energy.md#有界电荷的局部换位)有 $U(u,v)\lesssim K_u$。对任意 $u\in Q_r$，用[真二荷的相对幂降 (1)](../drift/cone.md)，有
$$
               K_u\lesssim R^{-\epsilon}G_{xu}G_{x'u}.
$$
可先取 $r\le R^{1/2}$，$R$ 充分大。此时所有 $G_{xu}$ 一致可比于 $G_{x0}$，$x'$ 同理，由[二点相对平移 (7)](../stress/mass.md#二点相对平移)和 $G_{x0}\gtrsim |x|^{-2}$ 得到。沿盒内长 $O(r)$ 的最近邻链用 (3)，得到 (1) 右侧以 $C r R^{-\epsilon}$ 取代 $C_* R^{-c}$。故可取 $c=\min(1/2,\epsilon/2)$，有界 $R$ 由复 Wick 及有限步比较补齐。

## 二荷纪录处的一段

写
$$
 a_l=l^{-3}\sum_{Q_l}G_{0z},\quad b_l=\sqrt{C(2\cdot 0-2le_1)},\quad
 B(l)=\max_{j\le l,\ j\ge1}(j/l)^\rho b_j,\qquad 3/2<\rho<3.
$$
固定 $C_0\ge1$，设正整数 $k$ 满足 $B(k)\le C_0 b_k$。写
$$
        A(z)=\lim_{|p|\to\infty}C(2z-0-p)/G_{0p},\qquad
        t(z)=A(z)/G_{0z}.
$$
取 $|u-v|\le k$。假设 $x$ 在 $u,v$ 的 $10k$ 邻域外，且
$$
  G_{xz}\asymp G_{xu}\quad (|z-u|\le 8k),\qquad
  \max(t(x-u),t(x-v))\le c_0 b_k/a_k ,
$$
其中 $c_0>0$ 只需按 $C_0,\rho$ 取充分小。则
$$
                 U(u,v)\lesssim (K_u+K_v) a_k/b_k .                 \tag{4}
$$
常数可依赖所给二点可比常数。这一步没有对 $x'$ 作额外要求。

取 $E=u+4ke_1+Q_k$。先固定一端 $y\in\{u,v\}$，记
$$
  W_z=C(x+z-2y),\qquad F_{zw}=C(x+z-y-w),\quad z,w\in E.
$$
由[纪录处的单臂和普通二点 (3)](../../embedding/association/residence-power.md#结论)，有 $G_{zy}\asymp a_k$，$t(z-y)\asymp b_k/a_k$。故用[无穷远三角 (2)](../drift/cone.md#小锥和两端)，
$$
     W_z\ge G_{xy} G_{zy}|t(z-y)-t(x-y)|\gtrsim G_{xy} b_k .
$$
另一方面，由复 Wick 和盒单位固定倍率可比，
$$
     F_{zw}\lesssim G_{xy}(G_{zw}+a_k),\qquad
     \sum_{z\in E} F_{zw}\lesssim |E|G_{xy}a_k.
$$
同一行和界对另一个指标也成立。

在[背景开迹 (1)](../../switch/background.md#定理)中取背景 $x-y$，起点 $x'$，终点 $y$。四个核的分子依次为 $K_y,U(y,z),W_z,F_{zw}$，共同分母 $G_{xy}$。每个不同的被访点 $z\in E$ 计权 $1/W_z$，以所访权重之和作 Cauchy–Schwarz，用一访等式和二访上界约去分母，得
$$
 \begin{aligned}
 \left(\sum_{z\in E} U(y,z)\right)^2
   &\le 4 K_y\sum_{z,w\in E} U(y,z) F_{zw}/W_z \\
   &\lesssim K_y |E| (a_k/b_k)\sum_{z\in E} U(y,z) .
 \end{aligned}                                                       \tag{5}
$$
这里第二行仅需 $W_z$ 下界。各位置固定时先在有限盒用第一行，再送自由极限。由此得
$$
                 |E|^{-1}\sum_{z\in E} U(y,z)\lesssim K_y a_k/b_k .
$$
在 (3) 中用共同的中间点 $z$ 对 $E$ 平均，即得 (4)。与[同一中心的二访](../../large-charge/collisionlimit.md#两条格点比较)相比，允许背景正腿与开迹起点不同，同时用单臂之差给出全部 $W_z$ 的下界。

## 首参数和首根留数

写 $M(f;g,h)=\langle Z(f)^2\bar Z(g)\bar Z(h)\rangle$。只用点态上界
$U(u,v)\le\eta G_{xu}G_{x'v}$，其中 $u,v$ 在 $f$ 的支撑，$x,x'$ 分别在 $g,g$ 或 $g,h$ 的支撑。则 $M(f;g,h)\le\eta PP_h$，$h=g$ 同样成立。由[参数分解及方向极点](../source.md)，总参数质量含可能的零原子为 $P$，且
$$
 \begin{aligned}
     P^2-\tfrac12 M(f;g,g)&=\sum_j\lambda_j^2\le \Lambda P,\\
     PP_h-\tfrac12 M(f;g,h)&=\int \lambda\,d\tau_h(\lambda).
 \end{aligned}
$$
第二行亦可由第一行左式沿 $g$ 作方向微分后除二，或在方向 Stieltjes 表示中比较一次项。故 $P-\Lambda\le\eta P/2$。若 $\eta<1$，首根单重，其余支撑至多为 $\eta P/2$。以 $P-\lambda$ 对 $\tau_h$ 积分，因总质量为 $P_h$，得 $P_h-\tau_h(\{\Lambda\})\le \eta P_h/(2-\eta)$。这就给出 (2)。
