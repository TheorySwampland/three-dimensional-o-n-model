# 热调和余量给每一只子球的共同入口律

**研究推导，待复核。** 接[平行面上的无限占据](lifetime.md)和[真实端值与调和投影](../fixed/profile.md)。只取固定共形场的非平凡物理荷 $\beta$，底能为三，正单位底态为 $v$。在[保球权及子球算子](../fixed/weight.md)的记号下，$d\rho=W^2dq,\ u=v/W,\ u_z=e^{z\cdot P}v/W$。记
$$
 S_s=e^{-sH},\quad C_b=e^{-bC},\quad
 \psi_{(s,y)}=(2s)^{-3}U_y L_s v .
$$
这里 $U_y$ 是水平平移，$L_s$ 将物理长度乘 $s$，$\psi_{(s,y)}$ 所在的半空间用正参数 $s>0$ 表离面的距离。下文的乘子和保正算子均可在非负可测函数上按单调极限使用。

## 结论

设 $h\ge0$ 在 $q$ 角图中同时满足
$$
               U_y h=h,\qquad S_s h=h,\qquad
                               0<\int v h\,dq<\infty.              \tag{1}
$$
将 $h$ 乘常数使末项等于一。特别可取非零且具有该矩的物理调和投影。定义
$$
 h_a=a^{-3}L_{1/a} h,\qquad
 \xi_a=64 C_1 h_a,\qquad
 p_a=\xi_a/W,\qquad F_a=\xi_a/v,\qquad a>0 .
$$
则对球内每个 $z$ 和每只严格内球 $B_r(z)$，有
$$
 \boxed{\begin{aligned}
       &\int p_a\,d\rho=1,\qquad
           \int u_z p_a\,d\rho=1,\\
       &J_{z,r}^* \xi_a=r^3\xi_{ar}.
 \end{aligned}}                                                     \tag{2}
$$
$J_{z,r}$ 是 $w\mapsto z+r w$ 在物理球图上的算子。这里用 $q$ 图给第二行。在 $\rho$ 图上把两边除以 $W$ 并相应共轭该算子。球心完全任意。

等价地，按 $p_a\,d\rho$ 抽一份角记录，再按 $u_w(x)d^3w/|B_1|$ 抽一点。其点边缘恒为球内均匀律。若只看点落在 $B_r(z)$ 内，按该球的正嵌入把记录改到子球，所得记录律恰为 $p_{ar}\,d\rho$，与 $z$ 无关。此处所谓改到子球用的是正核，未假定任意原格角记录都具有确定性的球面限制。

## 平移的有限公式

关键是整个物理空间上的有界算子恒等式
$$
 \boxed{\qquad
         C_1 J_{z,r}
                 = S_{(1+z_0-r)/2}\, U_{z_\perp/2}\, L_r C_1 .
       \qquad}                                                      \tag{3}
$$
$z=(z_0,z_\perp)$，第零坐标是[球图](../fixed/cayley.md#映射)的第一坐标。几何上，球图的反变换接特殊共形运动 $C_1$，正好是 $w\mapsto((1+w_0)/2,w_\perp/2)$。下面在有限带上验证，以便不局限在一个标量初级生成的后裔中。

在有限径向能带上写
$$
                        J_{z,r} b=e^{z\cdot P}r^D b .
$$
该式可由保球、同心缩小、保球三项的分解得到。具体地，[球面点场和创生态](../copy/cylinder.md)给 $e^{w\cdot P}b$ 为球内一点带标签 $b$ 的向量。对保球变换，先用该文的全部球面共形速度在一点标记上积分，旋转、保球推进、同心缩小沿所经紧内段都在同一球图内，稳定子只作用在原有限带内。对酉运动可把生成元移到酉作用的测试槽，对同心缩小直接用谱级数。复合后仿射图的稳定子只有伸缩 $r^D$。幂级数在 $|z|<1$ 按[生成元界 (2)](../copy/cylinder.md#生成元)范数收敛。

对单层 $b\in E_l\mathcal K$ 记其平面热向量为 $X_s(b)=e^{-sH}\phi_b(0)\Omega$。由[物理热板 (2)](../fixed/board.md#结论)及[欧氏平移后裔 (2)](../copy/covariant.md#结论)，
$$
 \begin{aligned}
        C_1 b&=2^{-l}X_{1/2}(b),\\
        C_1 e^{z\cdot P}b
           &=2^{-l}U_{z_\perp/2}X_{(1+z_0)/2}(b).
 \end{aligned}
$$
第二行先在 $z=0$ 逐阶求导，时间方向用 $P_0=i j(h_{\rm time})$。真实平移的正能谱锥及正热隙给实解析性，故延拓到球内。以 $r^l b$ 代入，使用 $L_r X_s(b)=r^l X_{rs}(b)$ 即得 (3)，再按有限带稠密性得到全式。右边的热距离严格为正。因各因子保正，取伴随后的等式也适用于非负函数。

## 角记录及归一

每一份 $h_a$ 仍是空间平移不变的热调和函数。由 $S_t\psi_{(s,y)}=\psi_{(s+t,y)}$，先在 $h$ 上把时间及平移移到另一端，得到
$$
          \langle h,\psi_{(s,y)}\rangle=1/8,\qquad
          \langle h_a,\psi_{(s,y)}\rangle=1/8 .
$$
后式由 $L_a\psi_{(s,y)}=a^3\psi_{(as,ay)}$ 即得。上段的第二式放 $b=v$，给 $\langle h_a,C_1 e^{z\cdot P}v\rangle=1/64$，积分得 (2) 首行。特别 $p_a$ 几乎处处有限。再由 (3) 给
$$
         J_{z,r}^* C_1 h_a=C_1 L_{1/r} h_a=r^3 C_1 h_{ar},
$$
这正是第二行。

将 $J_{z,r}$ 在 $\rho$ 图的版本记作 $\mathcal J_{z,r}$，它保正且
$$
         \mathcal J_{z,r}1
             =\frac1{|B_1|}\int_{B_r(z)}u_w\,d^3w
$$
由[子球权 (3)](../fixed/weight.md#任意子球及推进)。用这项作落入该球的概率，按 $\mathcal J_{z,r} f/\mathcal J_{z,r}1$ 给子记录的条件预测。由 (2)，对有界测试 $f$ 给出的联合均值就是 $r^3\int p_{ar} f\,d\rho$。再以 $u_w$ 作测试，$\mathcal J_{z,r}u_w=r^3 u_{z+rw}$ 说明子记录中重抽一点并按仿射图送回，给原条件点律在子球的限制。嵌套球只须用 $\mathcal J_{z,r}\mathcal J_{y,s}=\mathcal J_{z+ry,rs}$，在有限带由平移级数给出，继而由有界性推广。这里的各项都是正核等式，可直接用有限分割上的条件预测，不须选择全体实参数的一份联合可测路径。

## 用正底权变换

写 $d\mu=v^2dq$。对有界非负函数定义
$$
            T_{z,r}f=\frac{J_{z,r}^*(vf)}{r^3 v} .
$$
$J_{z,r}^* v=r^3v$，因为除底态以外没有能级能在 $J_{z,r}$ 后给底能系数。于是 $T_{z,r}$ 为保常数的正算子。用 (2)，
$$
 \boxed{\qquad
          T_{z,r} F_a=F_{ar},\qquad
          \int T_{z,r} f\,d\mu=\int f\,\frac{u_z}u\,d\mu .
        \qquad}                                                     \tag{4}
$$
对非负函数按递增极限同样成立。第一式将球内三方向平移的附加约束写成正算子恒等式，不需要先把 $F_a$ 放入无界降元的域。

例如取任意 $0<p<1$，则
$$
       \int F_a^p\frac{u_z}u\,d\mu\le \int F_{ar}^p\,d\mu\le1 .
$$
即使 $a$ 变化，左边也保持这个界。对 $z=0$，$T_{0,r}$ 是底态变换后的 $r^{D-3}$，用 $D$ 在本荷的单重底态和有隙性知
$$
              F_a\longrightarrow 1\quad\text{于 }L^1(\mu),
                                       \qquad a\downarrow0 .
$$
确实固定 $a_0$，先对 $F_{a_0}$ 的有界截断用二阶收敛，再用 $T_{0,r}$ 在 $L^1(\mu)$ 上的收缩。这个极限方向不能直接反过来用在[无穷远截幅](../fixed/profile.md#共同截幅的上盖)。

还可在 (1) 的假设中将 $h$ 换成
$$
        h^{(\epsilon)}
             =\frac{\epsilon}{\pi}\int_{\mathbb R}
                  h_{\exp b}\operatorname{sech}(\epsilon b)\,db
                     \qquad(\epsilon>0).
$$
归一性及调和性由非负换序，伸缩由变换 $b$ 的原点给出。于是相应 $F_a$ 可以同时满足
$$
       e^{-\epsilon |l|}F_a\le F_{a e^l}
                         \le e^{\epsilon |l|} F_a .
$$
以 $l$ 为复变量还可在 $|\Im l|<\pi/(2\epsilon)$ 作 $L^1(\mu)$ 值全纯延拓，只须在积分中平移核，在严格内带上用同一实核乘常数上盖。没有假定这种连续平均仍保持原来的真面截幅分布，也没有由 (4) 推出所有入口律均为 $F_a=1$。
