# 二次正则变化时的两份横向流

**条件定理，研究推导待复核。** 延续[正平台的谱边](edge.md)，$h>0$，$F(s)=A(s e_1)-hs$。本页假设 $F$ 在正半轴严格正，且
$$
     \lim_{s\downarrow0}\frac{F(s b)}{F(s)}=b^2\quad (b>0),\qquad
                 \int_0^1\frac{\sqrt{F(s)}}{s^2}\,ds=\infty .        \tag{1}
$$
例如 $F(s)\sim a s^2$ 或 $a s^2/\log(1/s)$，$a>0$。物理 GG 是否满足这些假设仍待研究。对[前页](dynamic.md)的端点 $0,D e_1$，将轴向改为从每一端向中间的对数距离。极限由左右各一族平面流给出，二者在此速度上没有耦合费用。

## 尺度

固定任一 $a>0$。在 $t\ge1$ 取光滑严格正的 $r(t)$，使
$$
          t^2 F(r(t)^{-2})\to a,\qquad
                   \theta(t)=\frac{t r'(t)}{r(t)}\to\tfrac12 .
$$
定义
$$
    \ell(t)=\frac{r(t)^2}t,\qquad
    \Lambda(t)=\int_1^t \ell(u)\frac{du}{u},\qquad
         L_D=\Lambda(D),\qquad s=s_D(t)=\Lambda(t)/L_D.
$$
有 $L_D\to\infty$ 以及
$$
      \sup_{1\le t\le D}\ell(t)/L_D\to0,\qquad
               \frac{\Lambda(bD)}{\Lambda(D)}\to1
                    \qquad(b>0).                                  \tag{2}
$$

确实，$F$ 的凸性与 (1) 给 $s F'_\pm(s)/F(s)\to2$，可在 $1$ 的左右取固定倍率的弦逼近。先按 $t^2 F(r_0^{-2})=a$ 严格解出 $r_0$，有 $d\log r_0/d\log t\to1/2$，按几乎处处的导数。以 $u=\log t$ 为变量，用偶的紧支光滑概率核卷积 $\log r_0(e^u)$，改动为 $o(1)$，所得导数仍趋于 $1/2$。在有界段任作正的光滑延拓即可。此时 $\ell(t)\sim r_0(t)^2/t$，换元 $s=r_0(t)^{-2}$ 使 $L_D$ 的发散等价于 (1) 的积分发散。又 $d\log\ell/d\log t=2\theta-1\to0$。对任意固定 $M>0$，在 $[t e^{-M},t]$ 上 $\ell$ 与 $\ell(t)$ 之比一致趋一，所以 $\Lambda(t)/\ell(t)\to\infty$，得 (2)。

## 读数

取 $T_D\to\infty$ 足够慢，使 $\Lambda(2T_D)=o(L_D)$、$T_D<D/10$。选光滑切口 $0\le\chi_D\le1$，支在 $(T_D,D/2)$，在 $[2T_D,D/3]$ 上等于一。对两份原流
$$
        v^-(t,y)=v(t,y),\qquad
        v^+(t,y)=(v_1(D-t,y),-v_\perp(D-t,y))
$$
分别从本端向内读，相当于右端镜像后反号。记 $s=s_D(t)$、$z=y/r(t)$，对每一份令
$$
       \rho_D^\pm(s,z)=r(t)^2 v_1^\pm(t,r(t)z),\qquad
             u_D^\pm(s,z)=t r(t)v_\perp^\pm(t,r(t)z) .
$$
取带切口的两份 $(\chi_D\rho_D^\pm,\chi_D u_D^\pm)$，在相应区间外延零。记这个算子为 $\Psi_D$。对原场是缓增分布的情形，左份读窗 $(f,g)$ 就给原测试
$$
      \frac{\ell(t)\chi_D(t)}{t L_D}
             \left(f(s_D(t),y/r(t)),
                         \frac{t}{r(t)}g(s_D(t),y/r(t))\right).
$$
右份对应反射。固定 $D$ 时均为 Schwartz 测试的连续映射，故 $\Psi_D$ 在强缓增分布空间连续。

## 结论

把原场费用 $[\mathcal I(v)-h D]/L_D$ 按 $\Psi_D$ 取下确界，得双份强缓增分布空间上的 $\mathcal J_D$。有
$$
 \boxed{\quad
     \mathcal J_D\xrightarrow{\ \Gamma\ }\mathcal J,\qquad
     \mathcal J=\sum_{\pm}
       \int_0^1\int_{\mathbb R^2}
                \left(\frac{h|u^\pm|^2}{2\rho^\pm}
                             +a(\rho^\pm)^2\right)dz\,ds .
 \quad}                                                            \tag{3}
$$
每份都要求是可积密度，在 $0<s<1$ 外为零，几乎处处的 $s$ 满足
$$
        \rho\ge0,\qquad \int\rho(s,z)\,dz=1,\qquad
           \operatorname{div}_z(u-z\rho/2)=0.                     \tag{4}
$$
零密度处横向流为零，动能取零。其它情形取无穷。 (3) 允许在两侧同时减去任一双份实 Schwartz 读数，次水平集共同相对紧，极小值收敛。

因此按[原 GG 两点磁通的概率约定](dynamic.md#真实磁通)，把该页坐标推前改成 $\Psi_D$，速度改为 $L^3 L_D$，就有好率 $\mathcal J-\min\mathcal J$。此处 $L$ 为第一步物理放大倍率，$k/L^2\to1$，仍先送 $N,L$ 后送 $D$。保留真实单点乘子并乘 $\exp(L^3 h D)$ 时，未归一费用为 $\mathcal J$。任意双份实 Schwartz 倾斜也保留这些结论，对数矩极限为读数减相应费用的上确界。证明沿用该页最后一段，固定 $D$ 时以连续映射收缩代替坐标同构。

## 有向长度与积分下界

令 $E=[\mathcal I(v)-hD+K]/L_D$，取[有向长度界 (4)](edge.md#余项和有向长度)的 $K$。在每份 $1<t<D/2$ 写 $\varepsilon(t)=r(t)/t$，$m_D=(\rho_D^2+\varepsilon^2|u_D|^2)^{1/2}$，省略左右记号。则 $E$ 控制以下非负量的两份之和，系数为一，
$$
  \int ds\,dz\left\{\frac h{\varepsilon^2}(m_D-\rho_D)
                          +t^2 F(m_D/r^2)\right\}.                 \tag{5}
$$
式 (5) 尚未乘切口。又 $\int \rho_D\,dz=1$。因此置 $\delta_D=\sup_{t\ge T_D}\varepsilon(t)\to0$ 有
$$
     \int\chi_D m_D\le1+\delta_D^2 E/h,\qquad
     \int\chi_D|u_D|\le C\sqrt{E(1+\delta_D^2 E)} .
$$
第二式用 $|u_D|^2\le (m_D-\rho_D)2m_D/\varepsilon^2$。故固定实窗可吸收，对 $E$ 有界的列有共同紧性，理由同[幂次情形](dynamic.md#紧性和下界)。带切口的 $m_D,\rho_D$ 在 $L^1$ 相差 $o(1)$。其极限非负。

(5) 的动能下界可先乘 $\chi_D$，再按该页对 $w\cdot u$ 测试即得。对余项，函数 $x\mapsto t^2 F(x/r^2)$ 在正半轴含零的每一紧段一致趋于 $a x^2$，由 (1) 与凸性。其在非负轴上的凸共轭亦在每个紧段一致趋于 $(q_+)^2/(4a)$。确实对有界 $q$ 先取足够远的固定弦令斜率高于 $q$，即可把共轭限制在共同紧段。因此乘 $\chi_D$ 后测任意紧支光滑 $q(s,z)$，下极限至少
$$
                 \int q\,d\rho-\int_{(0,1)\times\mathbb R^2}
                                       \frac{(q_+)^2}{4a}.
$$
由 $L^2$ 对偶性，$\rho$ 有平方可积密度，取上确界给 (3) 余项。还须证明质量不逃逸和 (4) 的散度式。

## 质量不逃逸

对同一端置 $k(t)=\int (|v|-v_1)\,dy$，$\int k\le E L_D/h$。从[横向流的球内界 (6)](edge.md#下界)的证明，任取 $b>0$ 有
$$
 \begin{aligned}
    \int_{|z|>b}|\rho_D(s,z)|\,dz
        &\le k(t)+\frac{1}{b r(t)}
                           \int_{x_1<t}|v_\perp(x)|\,dx,\\
    \int_{x_1<t}|v_\perp|&\le
                   \int_{\mathbb R} k+\sqrt2\int_0^t\sqrt{k(u)}\,du.
 \end{aligned}                                                     \tag{6}
$$
第一式以半径 $b r(t)$ 的截锥测试 $\rho_D$，再用整片的总变差至多 $1+k(t)$。第二式因负半侧 $v_1$ 的逐片积分为零，而 $0<u<t$ 的逐片 $\int |v_\perp|\le\sqrt{(1+k(u))^2-1}$。

第一项 $k(t)$ 乘 $\chi_D$ 按 $ds=\ell(t)dt/(t L_D)$ 积分至多 $\delta_D^2 E/h$。其余项的积分共同至多 $C(E+\sqrt E)/b$，因为
$$
    \int_u^\infty \frac{r(t)}{t^2}\,dt
             \le C\frac{r(u)}{u}\quad (u\ge1),\qquad
    \int_1^D \frac{r(u)}u\sqrt{k(u)}\,du
             \le \sqrt{L_D \int k}.
$$
第一式仅用充分大时 $\theta(t)\le3/4$。先换积分次序，$0<u<1$ 的部分直接用第一式在 $u=1$ 的界即可。于是横向质量紧，极限投影为 $ds$ 在 $(0,1)$ 的限制，因 $\chi_D\to1$ 于内点。动能 Cauchy 界同样排除横向流逃逸。

## 各片的散度

在 $s$ 的固定内紧段上，充分大的 $D$ 有 $\chi_D=1$。对支在该段的光滑紧支测试 $\psi(s,z)$，由原散度方程得
$$
  \int ds\,dz\ \left[
      \frac{\ell(t)}{L_D}\rho_D\partial_s\psi+
         \nabla_z\psi\cdot\big(u_D-\theta(t)z\rho_D\big)
                        +(2\theta(t)-1)\rho_D\psi\right]=0.
$$
确实原测试取 $\ell(t)\psi(s_D(t),y/r(t))/L_D$，末项来自对 $\ell$ 求导。由 (2) 及 $\theta\to1/2$ 可去掉第一项和末项，得到 (4)。用可数稠密的 $z$ 测试可对几乎处处同一个 $s$ 集成立。

## 平面逼近

对 (4) 的任一有限费用截面，记 $j=u-z\rho/2$。则
$$
   \int\frac{|u|^2}{\rho}
         =\frac14\int |z|^2\rho+\int\frac{|j|^2}{\rho}.             \tag{7}
$$
先用 $\min\{|z|^2,b^2\}-b^2$ 测散度，光滑近似合法。得 $\int_{|z|<b}|z|^2\rho=2\int_{|z|<b}z\cdot u$，由 Cauchy 有限。送 $b\to\infty$ 得有限二阶矩和 (7)。反之，有有限二阶矩且 $j$ 无散、末项有限即可。

以 $s$ 的有限分段平均逼近，凸性不增费用，约束不变，分段网距趋零时回到原分布。对各段再作以下平面逼近。取光滑映射 $\pi_b$，在半径 $b$ 的球内恒等，在半径 $2b$ 球外恒零，像在该球内，$\|D\pi_b\|\le C$，例如将 $z$ 乘光滑径向切口。把 $\rho$ 按 $\pi_b$ 推前，$j$ 作为流推前，即推前 $D\pi_b\,j$。后者无散，因为测试减去原点常数后再与 $\pi_b$ 复合有紧支。新测度的末项能量至多
$$
                    \int_{|z|\le b}\frac{|j|^2}{\rho}
                 + C^2\int_{|z|> b}\frac{|j|^2}{\rho}
$$
由条件平均的平方界即得。再同时卷半径 $\eta$ 的光滑径向概率核，末项仍不增，二阶矩最多增加 $O(\eta^2)$。固定 $\eta$ 时，推前后再卷与只卷原密度的 $L^2$ 差至多 $C_\eta\int_{|z|>b}\rho$。故先送 $b$ 再送 $\eta$ 即可得到光滑紧支的截面，保持 (4)，作用量上极限不增。

## 恢复场

固定上述有限份光滑紧支的截面。在两侧 $1<t<D/2$ 按 $s_D(t)$ 取相应分段。在每段内部放
$$
          \rho_D(s,z)=\rho(z),\qquad
                   u_D(s,z)=\theta(t)z\rho(z)+j(z).               \tag{8}
$$
按读数的逆变换定义 $v^\pm$。在 $\tau=\log t$ 坐标，原无散方程正是
$$
         \partial_\tau \rho_D+
               \operatorname{div}_z(u_D-\theta(t)z\rho_D)=0 .
$$
式 (8) 满足这条方程。按 $s$ 计的每片 (5) 费用在大 $t$ 时趋于 (3) 的相应截面费用。动能由 $h|u_D|^2/(2\rho_D)$ 控制，零密度时 $u_D=0$。余项在所有出现的有界密度和有界横向流上用 $t^2 F(x/r^2)\to a x^2$ 的局部一致性即可。$t\ge1$ 时每片费用有共同上界。$s$ 的删去区域长度为 $o(1)$，故有积分上界且切口后的读数收敛。

补足分段跳跃。各内分点在 $\tau$ 坐标上留宽一的过渡段。末段在到达 $D/2$ 前也留宽一，用于把两端末片都变成同一固定光滑紧支概率密度。所留区间不交，因为 $ds/d\tau=\ell(t)/L_D$ 的上确界趋零。过渡段的 $s$ 总长也趋零。

给定过渡前后两个截面密度，任取相互独立、以它们为密度的随机向量 $Z_0,Z_1$。在过渡段内令 $b$ 从零匀速增至一，取 $(1-b)Z_0+b Z_1$ 的密度作为 $\rho_D$。它有共同紧支且密度至多是原最大值的四倍，因为两个系数中至少有一个不小于 $1/2$。取 $u_D-\theta z\rho_D$ 为该密度乘给定当前位置时 $Z_1-Z_0$ 的条件平均，则方程成立，横向速度有界，故每片费用也有界。接缝上只要求密度匹配。中间平面两边的 $r(D/2)$ 相同，故还原后的法向通量也匹配。

最后每端 $t=1$ 的截面固定，按[圆柱封口](edge.md#上界)接回真实点。两单位球内及短接处只付固定费用。由此得到上界，依次对截面平滑和分段取对角列完成 (3)。实倾斜的说法由前面的吸收、紧性和连续读数给出。
