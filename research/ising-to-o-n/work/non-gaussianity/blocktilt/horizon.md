# 两根弱远腿在内盒只读总质量

**研究推导，待复核。** 三维最近邻零场球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度周期热力学极限 $\pi$。设 W。这里把[双远端的常数形状](../arrival/together.md#结论)推到双向增长的非牛顿内核，允许归一后的常数趋零。尚不在本页确定该常数的精确值。

## 结论

写 $z_i=s_i^1+\mathrm i s_i^2,\ G(i,j)=\pi[z_i\bar z_j],\ g_r=G(0,r e_1),\ b_r^2=\pi[z_0^2\bar z_{r e_1}^2],\ d_r=b_r/g_r$。$r,s\to\infty,\ r/s\to0$。两者及下文的 $t$（若用到）满足同一宽纪录
$$
      b_l\le C_0(R/l)^\rho b_R\qquad(1\le l\le R),
                             \qquad 3/2<\rho<2 .
$$
内端取[磁链](../tensor/apply.md#结论)子列，普通磁核极限记为 $\mathcal G$。要求存在趋于无穷的一列 $u$，使
$$
       \mathcal G(v)\le C_1(u/v)^{\rho'}\mathcal G(u)
                       \quad(0<v\le u),\qquad \rho<\rho'<3.           \tag{1}
$$
核的自变量标量表示欧氏半径。这包括[双向增长的回归列](../onset/recurrent.md#在两端有同一增长幂的纪录极限)。确实 $\mathcal G$ 为正 Yukawa 混合，向零处有 $\rho$ 次幂上界，若在无穷远有 $\mathcal G(u)=u^{\beta-3+o(1)}$ 且 $\beta>1$，可取 $u^{\rho'}\mathcal G(u)$ 向外的新最大值。没有假设 $s g_s/(r g_r)$ 或 $d_s/d_r$ 有正下界。

取两点 $a,b$，$|a|,|b|\asymp s$。若分开，要求 $|a-b|\asymp t,\ t\le s$；若重合，约定下式 $d_t=1$，无须 $t$ 的条件。记
$$
     \lambda=\frac{d_s^2}{d_r d_t},\qquad
     D_r(i,j)=\frac{\pi[z_i z_j\bar z_a\bar z_b]}
                         {2\lambda\,G(0,a)G(0,b)} .
$$
按格胞把 $D_r$ 看成核，$x=i/r,\ y=j/r$。取固定非负光滑紧支概率窗 $f_*$，记 $q_r=D_r(f_*,f_*)$，窗的格点权取各格胞积分。则
$$
 \boxed{\begin{gathered}
       q_r\asymp 1,\qquad
       D_r(f,h)=q_r\int f\int h+o(1),\\
       \sup_{|i|\le C r}\left|D_r(i,h)-q_r\int h\right|\to0 .
 \end{gathered}}                                                     \tag{2}
$$
$C$ 任意固定，$f,h$ 为有界盒上任意固定实可积窗。这里 $D_r(i,h)$ 的第一腿是**一枚实际格点**。特别，未除 $\lambda$ 时上式是 $o(\lambda)$ 误差。未把两枚内腿同时缩到同点。

## 相对平移

由[两团双边界 (1)](../onset/pin.md#结论)，$D_r$ 在每个固定倍数内盒上一致有界、逐点非负。两枚内腿相距 $\asymp r$ 时有正底，故 $q_r\asymp1$。下证对任意固定 $C$，
$$
        \sup_{|i|,|j|,|h|\le C r}
         |D_r(i+h,j+h)-D_r(i,j)|\to0 .                              \tag{3}
$$
为免把仅有的相对量丢在一阶格差中，先沿坐标方向做二阶格差。

先设有一根坐标轴使 $a,b$ 在同一侧且该坐标绝对值都有 $s$ 级正底。对内端的共同平移 $k$，$|k|\le c s$，$c$ 足够小，分开内外两团，留出 $s$ 级间隙。内端反射范数至多 $C g_s$，因为镜像同号两腿间只有跨面普通配对。外端反射范数至多 $C b_s/d_t$，用所引两团上界于外点对与它的镜像，外点重合时用单点二荷。按[空带格差](../../continuity/prediction.md#跨空带的微分)，两次格差的乘子在留出的空带付 $O(s^{-2})$。除以 $\lambda g_s^2$，得
$$
          |\nabla^2 D_r(i+k,j+k)|\lesssim_C s^{-2} d_r/d_s .         \tag{4}
$$
分母中 $G(0,a),G(0,b)$ 始终固定。

一般情形可先抽取 $a/s,b/s$ 的非零极限。若没有上述公共轴，二者在每根坐标轴上的极限坐标乘积均非正，故 $t\asymp s,\ d_t\asymp d_s$。把内腿共同平移改成两枚外腿分别反向平移，逐枚处理。每枚都可用其极限非零的一根坐标隔开，离另一外腿及内团有 $s$ 级间隙。此时两侧反射范数至多 $C\sqrt{g_s}$ 及 $C g_s^{3/2}$。后一反射平方中，内团两腿与另一外腿的距离、所有跨面距离都有 $s$ 级正底；用[同真空逐腿交换](../../large-charge/labelexchange.md#多标签交换)即可。故对每一份移动均有 (4) 的上界。移动第一枚以后仍预留同样间隙。

在每次坐标移动中，被估读数在长度 $c s$ 的格段上有统一绝对值界，因为两团上界在此一直有效。以 $H=\lfloor c' s\min(1,\sqrt{d_s/d_r})\rfloor$ 步的割线估一阶格差，得到每步 $O(1/H)$。确实误差为 $O(H d_r/(s^2 d_s))$。又
$$
        \frac{r^2}{s^2}\frac{d_r}{d_s}
          =\frac{r^2}{s^2}\frac{b_r}{b_s}\frac{g_s}{g_r}
                     \lesssim(r/s)^{2-\rho}\to0,
$$
故 $H/r\to\infty$，逐步相加得 (3)。这一论证也适用于重合的固定外点对，不需在 $d_s$ 的单位下直接控制一阶误差。

## 极限二次型

先用同一份正窗作两条远腿，即用
$$
    W=g_r\left(\frac{\delta_a}{G(0,a)}+
                    \frac{\delta_b}{G(0,b)}\right)
$$
代入[弱二荷 (1)](survival.md#结论)，也允许只用其中一项。所得 $D$ 的格点式就是以相应正线性组合取两条反腿，并用同一个 $\lambda$。两枚腿同在 $a$ 或同在 $b$ 的项另有因子 $d_t=O(1)$，故在同一规范内仍满足 (3) 和各局部有界性。下文先对这些平方窗逐个做，最后极化。

按局部弱星抽取极限 $D$。它是对称非负核，由 (3) 有共同平移不变性。对零积分实可积窗 $l$（紧支），
$$
                             D(l,l)\le0 .                            \tag{5}
$$
事实上[一访的矩阵 (1)](../traceaxis/active.md#一访的矩阵)给格点二次型在 $K(W,\cdot)=0$ 的空间上非正，$K=G/g_r$。这里 $K(W,i)$ 在每个固定内盒一致趋向同一严格正常数，用普通外腿在 $s$ 级间隙的一阶格差。给格胞窗 $l$ 减去 $o(1)$ 倍的固定概率窗即可在格点精确落入该空间。因归一后的核有局部上界，修正误差也是 $o(1)$；未把 $o(1)$ 再除以 $\lambda$。

设 $c^\pm$ 为有界连续非负紧支函数，作格胞取样。定义
$$
    \Gamma=I+\tfrac12(c^+\mathcal G c^-+c^-\mathcal G c^+),
          \qquad T= I-\tfrac12 c^+\Gamma^{-1}c^-\mathcal G
$$
其中 $\mathcal G$ 兼表示卷积算子。只在支撑和测试所在的固定盒中计算。若 $\Gamma$ 有正底，对非负光滑紧支 $f$ 有
$$
                               D(T f,T f)\ge0 .                     \tag{6}
$$
这是[任意弱二荷 (2)](survival.md#结论)。确实在各固定盒上 $\mathcal G$ 的格胞近似在算子范数收敛，割去近对后用分离收敛，近对的行和统一由 $O(\epsilon^{3-\rho})$ 控制。故 $T f$ 的格胞密度在二阶强收敛，$D$ 的极限可用局部有界性传递。下文的权各自可依测试和选取的有限多个球而变。

## 向外取许多互离的球

固定一个非负光滑概率窗 $f$，写 $f_y(x)=f(x-y)$，$a_f=D(f,f)$。由 (5) 及平移不变性，
$$
                         D(f,f_y)\ge a_f\qquad(y\in\mathbb R^3).
                                                                    \tag{7}
$$
以下在距离原点越来越远的球上选报告，反向使用[内向扇面](../frame/fan.md#相隔很远的尺度)的秩一计算。

给定充分大整数 $m$，从 (1) 中选 $m$ 个半径 $u_l$，逐个取得足够大。令 $\psi_l$ 为 $B(u_l e_1,u_l/32)$ 的均匀概率密度，$\eta=\sum_l f*\psi_l$。各个卷积支在 $B_l=B(u_l e_1,u_l/16)$，选球互不相交且最小半径趋于无穷。写 $a(z)=\mathcal G(z)$。在各 $B_l$ 上有 $a(z)\asymp\mathcal G(u_l)$ 及 $|\nabla\log a(z)|\lesssim u_l^{-1}$，由 (1) 与正 Yukawa 混合的导数界。向外固定倍数的下界也可由轴向对数凸及内端比较取得。于是可以要求
$$
   \left|\frac{\mathcal G f(z)}{a(z)}-1\right|\le m^{-3},
   \qquad
   \left|\frac{\mathcal G(z-z')}{2}
                \left(\frac1{a(z)}+\frac1{a(z')}\right)
                                -\frac12\right|\le m^{-3}            \tag{8}
$$
第二项在任意两只不同球上。确实较远球的势趋零，至较近球的距离产生的普通核与较远球自身的势之比一致趋一。

取 $\gamma=m^{-3/4}$，
$$
                  c^+=\sqrt{\gamma\eta},\qquad
                  c^-=\sqrt{\gamma\eta}/a .
$$
在 $L^2(\eta\,dz)$ 上写
$$
       C(z,z')=\frac{\mathcal G(z-z')}{2}
                     (a(z)^{-1}+a(z')^{-1}),\qquad
       C=\tfrac12\mathbf1\otimes\mathbf1+E .
$$
$E$ 的绝对行和一致有界。不同球用 (8)；同球用 $\eta\lesssim u_l^{-3}$，并以 (1) 估计球内积分，$\rho'<3$ 保证可积。故 $I+\gamma C$ 有下界 $1-O(\gamma)$，即 $\Gamma$ 有同一下界（按乘 $\sqrt\eta$ 作等距嵌入，余空间为恒等）。取
$$
            u=(I+\gamma C)^{-1}(\mathcal G f/a),\qquad
            T f=f-\mu,\qquad d\mu=\tfrac\gamma2 u\,\eta\,dz .
$$
此处的测度也记其密度。秩一部分加恒等的逆在最大模范数下至多二，对常数一的像为 $(1+m\gamma/2)^{-1}$。用 (8) 及 $E$ 的行和界再作 Neumann 展开，
$$
      u=(1+m\gamma/2)^{-1}(1+O(\gamma))+O(m^{-3})
                                \quad\text{逐点一致}.
$$
因此 $\mu\ge0$，总质量 $\theta$ 满足 $0<1-\theta\asymp1/(m\gamma)$，因为 $\gamma=o((m\gamma)^{-1})$。且 $\nu=\mu/\theta$ 满足 $\nu\ge(1-o(1))\eta/m$。

## 用零积分方向消去其余频率

由 (5) 有 $D(\nu,\nu)\le2D(f,\nu)-a_f$，代入 (6) 得
$$
     0\le D(f-\theta\nu,f-\theta\nu)
            \le(1-\theta)[(1+\theta)a_f-2\theta D(f,\nu)] .
$$
故 $\limsup D(f,\nu)\le a_f$。由核的非负性、$\nu$ 的下界和 (7)，
$$
      \frac1m\sum_l\int [D(f,f_y)-a_f]\psi_l(y)\,dy\longrightarrow0 .
$$
这里不需要 $D$ 在不断放大的盒上有统一界。记 $\|h\|_*^2=-D(h,h)$ 于零积分子空间，这是平移不变的半范数。上式每个被积项是 $\|f-f_y\|_*^2/2$。取平均值最小的一球，其半径趋于无穷。对任意固定平移 $z$，该球与其平移 $-z$ 的相交比例趋一，故可选 $y$ 使 $\|f-f_y\|_*+\|f-f_{y+z}\|_*\to0$。平移不变性给 $\|f-f_z\|_*=0$。由 (7) 的恒等式形式，$D(f,f_z)=a_f$ 对每个 $z$ 成立。

取 $f$ 为一列趋向单位点质量的光滑核，便知 $D$ 是常数核。具体地，任意两窗分别和 $f$ 卷积后的双线性值为 $a_f$ 乘两窗积分之积；先用一对固定概率窗令 $f$ 缩小以定出 $a_f$ 的极限，再对任意两窗使用局部一次逼近即可。

最后对 $W$ 的三种选择作减法，原 $D_r$ 的每个聚点都是常数核。取 $f_*$ 即给 (2) 的第一行。对一枚真正的内点，(3) 和另一窗的平移在一次范数下连续给出 $i/r\mapsto D_r(i,h)$ 在紧集的渐近等度连续性。先以小窗平均第一点，再将窗缩小，可得第二行。
