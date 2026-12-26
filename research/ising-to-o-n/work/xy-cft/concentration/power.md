# 真实共形报告的重合指数严格超过平方根

**研究推导，待复核。** 考虑三维最近邻零场自由 XY 在 $\beta_\chi$ 的一个标度协变磁场极限 $\Phi$，实二点为 $\delta_{ab}|x-y|^{-q}$，无接触，$1<q=2\Delta<2$。以
$$
            s_*=\min\left(2,q+\frac q{1+q}\right),\qquad
            \alpha_*=\frac{s_*-1/2}{s_*+1/2}>\frac12.
$$
若场不共形，则对每个 $0<\alpha<\alpha_*$、任意非零特殊共形参数 $v$、任一远离极点的开球 $D$，有
$$
 \boxed{\qquad
       1-\|P_{v,r}-P_{0,r}\|_{\rm TV}
                         \le 2 e^{-c r^{-\alpha}} .
 \qquad}                                                             \tag{1}
$$
这里 $P_{v,r}$ 是[共形变形磁场加独立白噪声](../packing.md#比较的量)的律，噪声标准差系数为 $r^{3/2-\Delta}$。无噪声也成立，可只读 $O(r^{-3})$ 枚光滑窗。若非共形已能由一个内部同色窗的一阶响应检出，则 $s_*$ 可取二。两个方向的相对熵另有[一次幂下界](clamp.md)。这些均为非共形时的必要后果，仍待反向的原格比较。

证明用[混色热隙](slot.md)、[向量层平方](vector.md)和[可逆转移的自归一指数](resolvent.md)。最后一个输入要在每板使用同一个反射奇模板。下文通过在读数上额外平均三个参数，使变形后的模板导数仍是有界读数。

## 带方向的磁探针

将共形映射 $g$ 对场的作用写为 $\mathscr M_g Y=\omega_g^\Delta Y\circ g$，因此 $\mathscr M_h\mathscr M_g Y=\mathscr M_{g h}Y$。以 $g_b$ 表原点固定的特殊共形映射。取固定光滑实向量窗 $f$，支在单位球中。记 $C(Y)$ 为 $\cos Y(f)$ 在两次内部坐标反射下的平均，置
$$
             c(b)= E C(\mathscr M_{g_b}\Phi).
$$
由[余弦响应](../packing.md#构造局部读数)，若不共形可取 $\ell=\nabla c(0)\ne0$。事实上内部反射不改期望，所有余弦响应均零则由极化恢复全部分离磁矩的一阶恒等式。

取 $a=\ell/|\ell|$，在 $O(3)$ 上取均匀概率 $dR$，在正实轴和 $\mathbb R^3$ 上取光滑非负概率密度 $\chi(\lambda)$、$\rho(b)$，支撑分别充分靠近一和零。定义向量读数
$$
     A(Y)=\int R a\, C(\mathscr M_{\lambda R g_b}Y)
                      \chi(\lambda)\rho(b)\,d\lambda\, db\,dR .
$$
这里 $\lambda R$ 为伸缩与旋转或反射。$A(Y\circ S)=S^{-1}A(Y)$ 对所有 $S\in O(3)$ 成立。

在每个中心 $z$ 读 $Y_{z,r}=r^\Delta Y(z+r\,\cdot)$。该单位下的白噪声为标准白噪声，故给定信号、积分噪声后，只须在 $A$ 中将 $\chi\rho$ 换成
$$
     k(\lambda,b)=\chi(\lambda)\rho(b)
                      \exp(-\|\mathcal T_{\lambda R g_b} f\|_2^2/2).
$$
$\mathcal T$ 是[磁窗换元](chart.md#有限试验)。由于 $R$ 是最外层正交变换，指数因子不依赖 $R$，且为光滑正函数。无噪声时用 $k=\chi\rho$。

[重心公式](../packing.md#构造局部读数)给出变形后的局部信号 $\mathscr M_{\lambda_z O_z g_{r b_z}}\Psi_y$，其中 $y=g_v(z)$，$\Psi_y=r^\Delta\Phi(y+r\,\cdot)$，$\lambda_z=\omega_v(z)$，$O_z=\lambda_z^{-1}Dg_v(z)$，$b_z=\omega_v(z)(v-|v|^2z)$。使用
$$
    \lambda_z O_z g_{r b_z}\,\lambda R g_b
                    = \lambda_z\lambda\, O_z R
                                          g_{b+\lambda r R^\top b_z},
$$
原场的相似不变性给局部读数均值
$$
 \begin{aligned}
 E_v A(Y_{z,r})
     &=\int R a\, c(b+\lambda r R^\top b_z) k(\lambda,b)
                                     \,d\lambda\,db\,dR\\
     &= c_1 r b_z + O(r^2),\\
 c_1&=\frac13\int \lambda\,a\cdot\nabla c(b) k(\lambda,b)
                                      \,d\lambda\,db>0 .
 \end{aligned}
$$
原律的均值为零。选单位向量 $e$ 和光滑非负单位积分权 $\psi$，支在 $D$ 内小球中，使 $e\cdot b_z\ge c_0>0$。从而
$$
                    T_r(Y)=\int \psi(z)e\cdot A(Y_{z,r})\,dz
$$
在两律的均值相差至少 $c_2 r$。

## 变形后的主项

给定磁场、积分噪声。在原律，直接对权 $k$ 的模板用[法向高矩 (3)](resolvent.md#反射时间排列不变的变系数)。在变形律，先换 $y=g_v(z)$，把参数 $r b_z$ 改为零定义主项。此时再换
$$
                    R'=O_z R,\qquad \lambda'=\lambda_z\lambda .
$$
$e\cdot R a$ 成为 $(O_z e)\cdot R'a$，密度为 $k(\lambda'/\lambda_z,b)/\lambda_z$。将 $O_z e$ 分解到三个固定坐标方向，各分量的权再乘 $\psi$ 和位置换元因子。每一项均满足[向量读数](vector.md#向量读数)条件。沿所取的坐标法向改变形状参数时，导数只落到紧支光滑的标量权及密度上，故仍为统一有界的同类向量读数。这里主项的场始终是 $\Psi_y$，在物理空间只共同平移板的中心。

于是两种主项的 $p$ 范数均至多
$$
                   C_{\sigma,\eta}\sqrt{pr}\,
                                      [r+p^\eta(pr)^\sigma]          \tag{2}
$$
对正偶数 $4p\le r^{-1}$ 成立，$3/2<\sigma<s_*$、$\eta>0$ 任取。同色窗时空间平均不混合内部方向，故可由[单色额外一次](slot.md#结论)取任意 $3/2<\sigma<2$。

## 余项

先改变参数 $b'=b+\lambda r R^\top b_z$，再积分。余项恰是同类余弦积分，系数密度中用
$$
                k(\lambda,b'-\lambda r R^\top b_z)-k(\lambda,b')
$$
代替 $k$。其绝对积分至多 $C r$，位置权的支撑紧，模板的支撑宽度和上确界都一致有界。余项不再要求镜奇。对任一固定位置的余弦减去均值，在任一时间方向上都有[普通偶词热隙界 (2)](sandwich.md#结论)，每枚付 $C(r/L)^q$，因为 Taylor 系数乘 $C^k\sqrt{k!}$ 后可和。因此对余项除以 $r$ 后的中心化积分，逐平面用[分板乘积](half.md#单层的镜奇高矩)及[逆距离联乘 (1)](projection.md)只需把幂换成 $q$。支在三维有界域的积分可先对固定高度的平面估计，再按高度作 Minkowski。得到中心化余项的 $p$ 范数至多
$$
                          C_\eta r[\sqrt p\, r+p^\eta(pr)^q] .       \tag{3}
$$
这个估计只需要 $1<q<2$。变形后没有用未知场的反射性。

两种报告各自给定磁场后的白噪声涨落，$p$ 范数至多 $C \sqrt p\,r^{3/2}$，用[固定多类分格](normal.md#两个真实分布)即可。所有所用局部测试的支撑半径至多 $C r$，即使同中心共享任意多个旋转窗也无妨。

## 取阶数

固定 $\alpha<\alpha_*$，取 $3/2<\sigma<s_*$ 接近 $s_*$，再取 $\eta>0$ 足够小，使
$$
                  (\sigma+1/2)(1-\alpha)-\eta\alpha>1 .
$$
取 $p$ 为 $r^{-\alpha}$ 向下取偶数。(2)–(3) 及噪声项均为 $o(r)$。在两均值中点判决，Markov 不等式给 (1)。若只取有限窗表，可在每个边长 $r$ 的位置格内按 $\psi$ 独立选一个点，同时独立选一份 $(R,\lambda,b)$ 模板，权改为该格质量。给定报告后，这是有界独立随机求积，误差的 $p$ 范数同样至多 $C\sqrt p\,r^{3/2}$。故可固定一份兼顾两律的表，按原来两种积分读数均值的中点作同一判决。每个固定 $r$ 可由[原格有限磁窗与白噪声](../packing.md#格点读法)先取格距极限。
