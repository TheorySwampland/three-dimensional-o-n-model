# 标量条件积分的逆算子平方

**研究推导，待复核。** 这里为[角响应的迹估计](trace.md)准备一个有限体积引理。做法是在标量 Poisson 方程的梯度上测试一个确定的空间逆矩阵。测试不保留圆盘的 Neumann 条件，所以要另作逐站截断。截断误差和标量块偏大时的误差都按真实律平均。

## 场、概率与记号

取[有孔正分解](../current/patch.md#非负分解与另外两枚标记)及[冻结几何](../current/patch.md#冻结的标量与可变的键)，$a=d5^{-h}$，$g=e\sqrt a$，$\ell=-\log g$，$t=2Be^2/a$，$\mu=\sqrt B\,g$。取任意充分大的常数 $B$，再固定足够大的 $K'$，最后令 $h$ 充分大。按[相位微分 (1)](phase.md#所用变量与输入)把真实作用误差的精度预留到 $J=12$。后面用 $o_{\rm pow}(1)$ 表小于 $g$ 任意固定幂的量，另有明确的 $g^J$ 项，不把这两种误差混用。

固定终点键 $U$、离散标记、孔数据和共同相位。$\pi$ 是[固定相位标量律](phase.md#固定相位的导数)，在 $\Lambda$ 内的半径 $\ell^3$ 圆盘积上密度正比于 $e^{-S}$。以下 $\mathbb E$ 还对所有已固定的数据按真实分解的边缘积分。因此 $\mathbb E$ 中涉及标量模长的事件可用原真实律估计。写 $D_U$ 为[空间协变差分](curvature.md#结论)，向量 $v$ 有两个实分量，按站点在 $\Lambda$ 外延零。空间计数范数和质量范数分别为 $\|v\|_2$ 和
$$
                \|v\|_\mu^2=\|D_Uv\|_2^2+\mu^2\|v\|_2^2 .
$$
标量积分坐标的微分另记 $\partial_Z$。约定
$$
   M=\partial_Z^2 S,\qquad
   H=\partial_Z^2 V^{\rm f}(0,U)\big|_{\Lambda\times\Lambda}.
$$
$H$ 在读到的内外标量全为零时求取，保留真实圆周键。给定几何和键，$H$ 与积分变量无关。中心集按[实际局部作用](phase.md#所用变量与输入)取定，$V^{\rm f}$ 包含经典项及相互作用。由[折叠强凸性](curvature.md#结论)和[真实二阶误差](phase.md#固定相位的导数)，
$$
 \begin{aligned}
     (v,Hv),\ (v,Mv)&\ge c\|v\|_\mu^2,\qquad
          \|H\|+\|M\|\le C,\\
     |H_{xy}|&\le Ce^{-c d(x,y)},\qquad
     \sup_x\sum_y(1+d(x,y)^2)e^{c\mu d(x,y)}|M_{xy}|\le C .
 \end{aligned}                                                     \tag{1}
$$
矩阵元取两实分量块范数。任一主子阵都继承相应的零延拓下界。空内区各向量读零。

令 $r=a/L$，$L\ge1$，$V=r^{-3}$。取一个边长 $O(r^{-1})$ 的确定格盒 $D_0$，取它的 $\lceil1/r\rceil$ 邻域 $D_1$。两者大小至多 $CV$，允许取周期邻域。用
$$
          D=\Lambda\cap D_1,\qquad R_D=(H_{DD})^{-1}
$$
表示限制空间和其逆，$R_D$ 按矩阵外延零。

## 结论

令 $Y$ 是每个条件圆盘积上的实 $C^1$ 读数，$G=\partial_Z Y$。假设某个固定 $p$ 有
$$
 \begin{aligned}
 |G_x|&\le C\ell^p e^{-c d(x,D_0)},\\
 \mathbb E(G,H^{-1}G)&\le C V,\qquad
       \mathbb E\|R_D G\|_2^2\le C V/\mu .
 \end{aligned}                                                      \tag{2}
$$
第一项为逐配置上界。以 $\mathcal L=-\Delta_Z+\partial_Z S\cdot\partial_Z$ 表条件律的 Neumann 算子，置
$$
          v=\partial_Z\mathcal L^{-1}(Y-\mathbb E_\pi Y).
$$
则
$$
      \boxed{\quad
        \mathbb E\big(\|v\|_\mu^2+\|\partial_Z v\|_{\rm HS}^2\big)
                   \le C V,\qquad
        \mathbb E\|v\|_2^2\le C V/\mu .
             \quad}                                                \tag{3}
$$
常数独立于 $B,L$ 及充分大的环面。仅用质量下界除以 $\mu^2$ 会在第二项多损一个 $\mu^{-1}$。下文 $B$ 的充分大门槛只用已有的局部类、块阈值及固定梯度下界。

## 边界上的梯度方程

在条件积分中令 $w$ 为 $H^1$ 向量，其在每个圆盘面上的法向分量为零。记 $\Sigma_x$ 为 $|Z_x|=\ell^3$ 的那一面，$d\pi_\partial$ 为同一归一密度乘面测度。定义
$$
 \mathfrak t(v,w)=
       \mathbb E_\pi\big[\langle\partial_Zv,\partial_Zw\rangle_{\rm HS}
                                     +(Mv,w)\big]
        +\ell^{-3}\sum_{x\in\Lambda}
                     \int_{\Sigma_x} v_x\cdot w_x\,d\pi_\partial .
$$
上面的 $v$ 属于同一切向空间，且
$$
                   \mathfrak t(v,w)=\mathbb E_\pi(G,w).             \tag{4}
$$
确实对光滑的标量解 $b$ 先用 $\partial_Z\mathcal L b=\mathcal L\partial_Z b+M\partial_Z b$。在 $\Sigma_x$ 沿切向量微分 $n\cdot\partial_Z b=0$，其中 $n$ 是外法向，得 $\partial_n(\partial_Z b)\cdot w=-\ell^{-3}\partial_{Z_x}b\cdot w_x$。分部积分即得上式中的边界项。在圆盘积上用[Neumann 图范数逼近](../diagonal/kernel.md#统一凸性与局部协方差)，先取各因子本征函数的有限张量和。逼近时 $\mathcal L b$ 在 $L^2$ 中收敛，左端对 $\partial_Z\mathcal L b$ 的一阶导数可移给 $w$ 和密度，因 $w$ 切向无边界项。逼近列的梯度在 $H^1$ 中收敛，边界迹也收敛。故 (4) 对所述任意 $w$ 成立，不要求它自身为梯度。

由 (1) 对 $v$ 有 $(v,Mv)\ge c\|v\|_\mu^2$。下面还需要
$$
                   (v,Mv)\ge c'(v,Hv) .                            \tag{5}
$$
为此只需 $H$ 的相应上界。按[折叠核的比较 (8)](curvature.md#逐站-hessian-的比较)在 $Z=0$ 处取双边误差。平坦的自由核 $A_s$ 加输运后，由零行和及指数尾，
$$
       |(v,A_s^U v)|\le\tfrac12\sum_{x,y}|A_s(x,y)|
                      |v_x-T_{xy}v_y|^2\le C\|D_Uv\|_2^2 .
$$
平坦负质量的代价是 $O(a^2)\|v\|_2^2$，相互作用最多 $C(1+B)g^2\|v\|_2^2$。曲率项按该页块平均界给 $g^2\mathcal T_X(v)\le C\|v\|_\mu^2$，故得 (5)。在 (4) 取 $w=v$，用 $H$ 和 $H^{-1}$ 的 Cauchy–Schwarz 及 (2)，即得 (3) 首式。

## 不随体积增长的粗界

令 $W$ 为空间站权 $\exp(-c_0\mu d(x,y))$，$x$ 固定，权作用在 $y$。由 (1) 和[对称共轭的二次误差](response.md#协变范数与指数权)，取 $c_0$ 足够小即有
$$
                (Mv,W^2v)\ge c\mu^2\|Wv\|_2^2 .
$$
在 (4) 取 $w=W^2v\,\psi(\|Wv\|_2^2)$，$\psi$ 非负、不减、有界，导数有紧支撑。该映射对 $v$ Lipschitz，保持切向条件。梯度项除非负的加权平方外，多出 $\psi'|\partial_Z\|Wv\|_2^2|^2/2\ge0$。边界项也非负。因此在 $\|Wv\|_2>\sup_Z\|WG\|_2/(c\mu^2)$ 处取正、在该阈值以下取零的 $\psi$ 给出
$$
             |v_x|\le C\mu^{-2}\sup_Z\|WG\|_2
                  \le Cg^{-C'} e^{-c'\mu d(x,D_0)}
                       \qquad \pi\text{ 几乎处处}.                \tag{6}
$$
最后用 (2) 和指数权的平方和。特别 $D$ 外的向量平方和为 $o_{\rm pow}(1)V$，因为 $\mu/r\ge c/g$，按距 $D_0$ 的指数求和至多再付 $C\mu^{-3}|D_0|$。

在 $H_{DD}$ 上同一共轭估计给
$$
       |(R_D)_{xy}|\le C\mu^{-2} e^{-c\mu d(x,y)},\qquad
       \|R_D\|_{\infty\to\infty}\le C\mu^{-5}.                      \tag{7}
$$
直接把权心放在列或行端点，利用共轭后的对称部分正下界取逆即可。还由 (1) 有 $\|R_D z\|_2\le C\mu^{-2}\|z\|_2$，$\|D_U R_D z\|_2\le C\mu^{-1}\|z\|_2$。

## 逐站截断的逆测试

对每个站 $x$ 取光滑乘子 $C_x(Z)$，在 $|Z_x|\le\ell^3/2$ 处为一，$|Z_x|\ge3\ell^3/4$ 处为零，中间介于零一，导数有界且只对 $Z_x$ 非零。记乘法矩阵为 $C_Z$。再记 $B_x$ 为以下事件的并。

* $|Z_x|>\ell^3/2$。
* $x$ 所属的块 $D'$ 满足 $s_{D'}>S_Z$，其中 $s_{D'}=|D'|^{-1}\sum_{y\in D'}|Z_y|^2$。

由[真实正半轴的矩界 (1)](../guard/half.md#结论)，在 $S_Z$ 足够大时
$$
      \sup_x\Pr(B_x)\le C e^{-c\ell^3},\qquad
      \mathbb E\sum_{x\in D}\mathbf1_{B_x}\le C V e^{-c\ell^3}.       \tag{8}
$$
例如取矩阶 $\lfloor c\ell^3\rfloor$，块边至少 $\ell^4$，故阈值可取矩范数的两倍。对单站用 $O(\ell^{3/2})$ 的模长矩范数。此处的概率有原标记及相位的全平均，$D$ 为随机集只需放大到确定的 $D_1$。不能要求固定每份外部数据后都有 (8)。

在 (4) 中取
$$
                        w=C_Z R_D C_Z v .
$$
该向量在各面对应的两分量为零，故允许作为测试，且整个边界项为零。梯度项中两个乘子都不被求导的部分为 $\sum_k(C_Z\partial_k v,R_D C_Z\partial_k v)\ge0$。其余两项的期望绝对值均为 $o_{\rm pow}(1)V$。具体地，矩阵
$$
    Q_k=(\partial_k C_Z)R_D C_Z v+C_ZR_D(\partial_k C_Z)v
$$
满足 $\sum_k\|Q_k\|_2^2\le Cg^{-C'}\sum_{x\in D}\mathbf1_{B_x}$，由 (6)–(7) 及每个 $k$ 的导数只读本站。用 (8) 和 (3) 首式作 Cauchy–Schwarz 即可。同理
$$
   \|w-R_Dv\|_2^2\le Cg^{-C'}\sum_{x\in D}\mathbf1_{B_x}
$$
由分别去掉外、内乘子得到。用 (1)、(2)、(3) 首式控制其它因子的完整二阶范数，故由 (4)
$$
           \mathbb E(Mv,R_Dv)
                \le \mathbb E(G,R_Dv)+o_{\rm pow}(1)V .             \tag{9}
$$
由于 $R_D$ 在 $D$ 外为零， $\mathbb E(Hv,R_Dv)=\mathbb E\|v\|_2^2+o_{\rm pow}(1)V$，交叉块用 (6) 的 $D$ 外尾和 (7)。记 $U_2=\mathbb E\|v\|_2^2$，(2) 给
$$
      U_2\le C\sqrt{U_2 V/\mu}+
             \mathbb E |((M-H)v,R_Dv)|+o_{\rm pow}(1)V .            \tag{10}
$$

## 非线性标量项

$[\,\cdot\,]_x$ 表[折叠时的指数卷积](curvature.md#折叠路径与加权求和)，未读到的标量取零。令
$$
         \mathcal U(z)=\sum_{x\in\Lambda}[|Z|^2]_x |z_x|^2
                    +\sum_{D'\subset\Lambda}s_{D'}\|z\|_{2,D'}^2 .
$$
对任意两向量，
$$
   |((M-H)z,z')|
     \le Cg^2\mathcal U(z)^{1/2}\mathcal U(z')^{1/2}
                    +C_{B,J}g^J\|z\|_2\|z'\|_2 .                  \tag{11}
$$
对折叠作用在固定 $U$ 下只改变标量。由标量反号和[四阶导数的局部界](action.md#局部导数与纯角项)，Hessian 差每站至少含两枚 $gZ$，长路径按[折叠求和](curvature.md#折叠路径与加权求和)支付。对相同向量的绝对型至多 $Cg^2\sum_x[|Z|^2]_x|z_x|^2$。惩罚的对角项和秩一项都在本块至多 $Cg^2 s_{D'}\|z\|_{2,D'}^2$，由[惩罚 Hessian](action.md#块平均与软惩罚)及 Cauchy–Schwarz。对称型在相同向量的双侧控制可由极化和重标传给两向量。真实局部误差另用[固定相位界 (1)](phase.md#所用变量与输入)。

依[曲率证明的块估计](curvature.md#逐站-hessian-的比较)，先把 $|z_x|$ 移到权所在的站，再在块内减去平均。点截断为 $\ell^3$，块边长 $O(\ell^4)$，故
$$
    \mathcal U(z)\le
      C\|z\|_2^2+C\ell^{14}\|D_Uz\|_2^2
           +C\ell^6\sum_{x\in\Lambda}\mathbf1_{B_x}|z_x|^2 .
$$
对 $z=v,R_Dv$，末项期望按 (6)–(8) 及 $D$ 外尾均为 $o_{\rm pow}(1)V$。于是
$$
 \begin{aligned}
       \mathbb E\mathcal U(v)&\le C(U_2+\ell^{14}V),\\
       \mathbb E\mathcal U(R_Dv)&\le C\mu^{-4} U_2+o_{\rm pow}(1)V .
 \end{aligned}
$$
第二式用 $\ell^{14}\mu^2=o(1)$。将 (11) 代回 (10) 得
$$
    U_2\le C\sqrt{U_2 V/\mu}
            +\big(C/B+C_{B,J}g^J\mu^{-2}\big)U_2+C\ell^{14}V .
$$
先取 $B$ 足够大，再取 $h$ 大即可吸收。因 $\ell^{14}\le 1/\mu$，(3) 得证。关键在于 $H$ 保留了零标量时的全部背景角，(11) 无需支付一阶联络误差。
