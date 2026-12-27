# 平面能量二次矩的相对共形误差

**研究推导，待复核。** 三维最近邻临界自由 XY 的任一磁聚点，按单色距离一的二点归一。以 $\theta=\operatorname{tr}T$ 表[单应力分布](../pulse/contact.md)在分离处的迹。保留[面积热估计](area.md)的 $d(v),d_\Phi$，其中 $\nu>0$ 取充分小，兼顾[磁点的相对余项](../pulse/response.md)。本页不用 W。

## 结论

记单色二点为 $G_\Phi(r)$，用实际的单位距斜率
$$
             \Delta_\Phi=-\tfrac12(\partial_r\log G_\Phi)(1)
$$
给磁窗加权。$F,G$ 为固定的正侧光滑体窗多项式，$f,g$ 为整面预测。$J_\Phi F$ 表各腿位置按 $K(x,z)=(2zx,z^2-|x|^2)$ 移动、权为 $2\Delta_\Phi z$ 的一阶导数，即对一枚测试 $\varphi$ 作 $-\operatorname{div}(K\varphi)+2\Delta_\Phi z\varphi$ 后逐腿求和。置
$$
        Q_\Phi(f,g)=\int |x|^2e_{f,g}(x)\,d^2x,\qquad
        \mathcal J_\Phi(F,G)=E[(J_\Phi F)\,\vartheta G].
$$
有
$$
   \boxed{\quad
       |\mathcal J_\Phi(F,G)-Q_\Phi(f,g)|\le C_{F,G}d_\Phi .
       \quad}                                                       \tag{1}
$$
对任意 $\Phi_n\to\Phi$，若 $d_{\Phi_n}>0$ 且 $\theta_n/d_{\Phi_n}$ 对全部分离磁点配对有极限，则
$$
        \frac{\mathcal J_{\Phi_n}(F,G)-Q_{\Phi_n}(f_n,g_n)}
                         {d_{\Phi_n}}                              \tag{2}
$$
亦有极限，只由这些配对及极限磁律决定。若归一配对极限全部为零，(2) 趋零。$\mathcal J_\Phi$ 的第一个参数暂保留正侧代表本身，不假设在非共形场上已经下降到反射商。

## 从等时通量到高度权

用 $u_z^{ij}(x)$ 表对中面预测的应力，$u_z=\sum_i u_z^{ii}$。令
$$
            C_\Phi(f,g)=
               -\int |x|^2\langle T_{33}(x,0)F\vartheta G\rangle\,d^2x .
$$
在 $z>0$ 写 $V_{ij}(x,z)=E[u_z^{ij}(x)fg]$。由[能量与应力 (1)–(3)](edge.md#结论)、[镜奇估计 (2)](distance.md#近面和远环)及[无穷远估计](../pulse/contact.md#光滑删球和无穷远)，有
$$
        Q_\Phi(f,g)
          = C_\Phi(f,g)+2\int_{z>0}z E[u_z(x)fg]\,d^2x\,dz .       \tag{3}
$$
给出边沿取极限的步骤。取 $\chi_L$ 为三维径向截断，在 $Q_L$ 上恒为一，支在 $Q_{C L}$，梯度 $O(1/L)$。为使截断后的对称梯度在零面上仍消失，在 $\chi_L K$ 上补入切向速度
$$
          (z\,|x|^2\nabla_x\chi_L(x,0)\,\zeta(z/L),0),
$$
$\zeta$ 光滑紧支，在零附近恒为一。所得 $v_L$ 在中面为 $-(0,0,h_L)$，$h_L=\chi_L(x,0)|x|^2$，切向速度在高度 $\rho$ 为 $\rho\nabla h_L+O_L(\rho^3)$，法向速度为 $-h_L+O_L(\rho^2)$。由空间二阶导数有界，$|\operatorname{sym}D v_L|\le C z$。在固定 $L$ 时用[真能量式 (2)](edge.md#结论)并对 $z>\rho$ 的 $V$ 作守恒分部积分，真空项即
$$
           \int_{z>0}\partial_j(v_L)_i V_{ij}\,d^2x\,dz .
$$
为核实边界误差，切向首项按[混合边界弱收敛](edge.md#边界与尾部)消去。余量项中 $\rho^2$ 乘固定光滑空间测试的 $u_\rho^{33}$ 二阶有界，按空间二点 $C(|x|^2+4\rho^2)^{-3}$ 卷积即可；与任意有热隙磁测试配对趋零，故弱趋零。切向更高次项同理。在无接触的零面邻域及远端，$V$ 等于 $F\vartheta G$ 单应力减去镜奇配对，故 $z|V|$ 绝对可积。其余固定正距紧盒内直接用球面代表。让 $L\to\infty$，用[能量的二次尾](edge.md#结论)及 $\operatorname{sym} DK=2zI$，即得 (3)。由[面积热估计 (7)](area.md#高度权的迹配对)，(3) 的积分项至多 $C_{F,G} d_\Phi$，其相对极限由[切向频率 (2)](frequency.md#结论)给出。

## 对正侧的接触作一次配平

记单应力分布的带权迹为 $\theta_Y^{[\Delta_\Phi]}=\operatorname{tr}T_Y^{[\Delta_\Phi]}$，采用[全碰撞分布 (1)、(3)](../pulse/contact.md#结论)。用 $K$ 乘高于零面的阶跃逼近，在正侧几何 Ward 式中先取大球截断再撤去，得到
$$
          \mathcal J_\Phi(F,G)-C_\Phi(f,g)
                  =\int 2 z_+\,\theta_{F\vartheta G}^{[\Delta_\Phi]}(y)\,d^3y .
                                                                    \tag{4}
$$
阶跃导数项因 $K(x,0)=(0,0,-|x|^2)$ 给 $C_\Phi$。阶跃过渡处与两侧窗有固定正距。

对任一互离点表 $Y$，$M=E Y$。令 $L_\Phi(v)$ 为[归一伸缩响应 (5)](../pairsector/orbit.md#绝对可积的归一响应)的单腿参考项。即先读单位距的参考磁点对，再取迹配对除以二点，按互补光滑权保留原点一端。对 $a(y)=2 z_+$，有精确的合并积分
$$
 \int a(y)\theta_Y^{[\Delta_\Phi]}(y)\,d^3y
       =\int\left[a(y)\langle\theta(y)Y\rangle
                  -M\sum_j a(y_j)L_\Phi(y-y_j)\right]d^3y .         \tag{5}
$$
取同半径 $\rho$ 作删球。在参考对的伸缩恒等式中，左边是 $-2\Delta_\Phi$ 乘该二点，迹积分的两份互补权相等。因此
$$
             \int_{|v|>\rho}L_\Phi(v)\,d^3v
                      =-\Delta_\Phi-4\pi k_\Phi(\rho)+o(1).
$$
这正好抵消每枚磁腿的带权迹接触。对于其它点的小球，参考项光滑，故得 (5)。不需要单独存在 $k_\Phi(0+)$。

(5) 的右边绝对积分至多
$$
                      C_m d_\Phi P(Y)D^{-\nu},
$$
其中 $D$ 为最小点距截到一，$P(Y)$ 为[相对余项 (7)](../pulse/response.md#单磁接触的相对误差)的各磁点最近邻单位之积。确实在固定大球内用该式，额外的 $(a(y)-a(y_j))L_\Phi(y-y_j)$ 由 Lipschitz 界消去一个奇次幂，按该文 (3)、(5) 只付 $C d_\Phi$。在大球外用该文 (6)，使 $\nu$ 小于远端严格幂，允许多乘一次距离。最近邻单位的积乘 $D^{-\nu}$ 对重叠磁窗仍局部可积。因此可在 (5) 中按所有磁窗积分，(4) 的右边有 $C_{F,G}d_\Phi$ 上界。由相同支配，右边除以 $d_\Phi$ 后在给定的相对极限中收敛。结合 (3) 得 (1)–(2)。

## 两份聚点的比较

于是对任意 $\Phi,\Psi$ 与共同固定测试，
$$
  |(Q_\Phi-Q_\Psi)-(\mathcal J_\Phi-\mathcal J_\Psi)|
                                      \le C_{F,G}(d_\Phi+d_\Psi).
$$
各自按本场的投影和斜率计算。若两者共形，右端为零。此时其二次能量的差可完全用相同的光滑磁测试及两处磁维数表达。该比较尚未控制沿原格相邻尺度的 $\mathcal J$ 总变差，也未给出不同共形场之间的强制分离。
