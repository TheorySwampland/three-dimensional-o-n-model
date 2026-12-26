# 零磁化时最低格频的分布不能留在有序尺度

研究推导，待复核。三维最近邻单位球面，$N\ge2$，任意偶周期边长 $L$，$\beta$ 在任意正紧区间，严格零场。沿用[四段反集中](spread.md)的 $V=L^3$、$M=\bar s$、$b=\mathbb E|M|^2$、一根绕数 $W$、$K=\mathbb E W^2$。时间层指标为 $j=0,\ldots,L-1$，$\omega_j$ 为第 $j$ 张完整自旋层。写
$$
             R_L=\sqrt{\log(2+L/(1+K))}.
$$

## 低频平移

令 $g_j$ 是实周期表，满足
$$
       |g_j|\le C,\qquad |g_j-g_{j+1}|\le C/L,\qquad
                   L^{-1}\sum_j g_j^2\ge c>0.
$$
取一根内轴 $X$，再取与它垂直的 $k$ 根正交单位轴组成子空间 $E$，$1\le k\le N-1$。定义
$$
      Y_g=\frac{\sqrt L}{V\sqrt b}
                  \sum_{j}\sum_{x\in\text{第 }j\text{ 层}}g_j X_x .
$$
同一层内允许任意有界可测复乘子 $F_j(\omega_j)$，模至多一，在 $X\oplus E$ 上的全层共同转动下不变。对任意 $0<\gamma<\min(k,(N-1)/2)$，
$$
 \boxed{\quad
   \left|\mathbb E\left[e^{\mathrm i u Y_g}\prod_j F_j(\omega_j)\right]\right|
       \le C_\gamma (1+|u|R_L)^{-\gamma}
                          + C_\gamma |u| R_L^2/\sqrt L ,
                  \qquad u\in\mathbb R .
      \quad}                                                       \tag{1}
$$
常数允许依赖 $c,C,N$ 和所给正紧温区。特别地，任取实可测、满足相同转动不变性的逐层读数 $f_j$，无需大小限制。对 $0<\eta<\min(1,(N-1)/2)$，$0<r\le R_L$，
$$
   \boxed{\qquad
       \sup_a\Pr\left(\left|Y_g-\sum_j f_j(\omega_j)-a\right|\le r\right)
          \le C_\eta (r/R_L)^\eta
                       +\frac{C_\eta R_L^2}{r\sqrt L}.
          \qquad}                                                   \tag{2}
$$
只要求一张内平面上的转动不变性即足以用 (2)。

若 $L\to\infty,\ \beta_L\to\beta$ 且 $m_*(\beta)=0$，则 $K=o(L)$，见[绕数上界](spread.md#反集中与最低格频)。所以对每个固定 $r>0$，(2) 左侧趋零。例如 $g_j=\sqrt2\cos(2\pi j/L)$ 给
$$
               \mathbb E Y_g^2
                   =\frac L N\frac{\widehat G(2\pi e_1/L)}{\chi_L}.
$$
[最低频方差 (2)](spread.md#最低非零格频)已给出这个二阶矩发散。这里进一步排除了任何移动的有界区间留有正概率的可能，也允许扣除上面的逐层预测。正磁化时同一余弦读数沿二次幂边长有界于二阶矩，故 $Y_g$ 在两个温区确有不同性质。

## 逐层转动的整函数估计

本节允许 $V_j(\omega_j)$ 为任意模至多一的可测复函数，暂不要求不变性。在给定单位 $e\in E$ 后，令 $O_\alpha$ 是 $X,e$ 平面内角 $\alpha$ 的转动，符号使 $(O_\alpha s)^X=X(s)\cos\alpha+(e\cdot s)\sin\alpha$。实轴上的函数
$$
      H_e(t)=\mathbb E\prod_j V_j(O_{t g_j/\sqrt L}\omega_j)
$$
有整延拓，满足
$$
        |H_e(t)|\le
         \prod_j\left(\mathbb E
                       \exp(\sqrt L(g_j-g_{j+1})\operatorname{Im}t\,W)
                      \right)^{1/L}.                                \tag{3}
$$
事实上，令 $T$ 为分摊一半层内作用的正转移，$U_\alpha$ 为全层的酉转动。对实 $t$ 改变积分变量，将转动都移到层间，乘积迹中的每个乘法算子仍是原 $V_j$。在整数荷 $q$ 的空间上 $T U_\alpha$ 为 $T$ 乘以 $e^{\mathrm i q\alpha}$，故可复化。特别
$$
       \|T U_\alpha\|_L^L
                  =\operatorname{Tr}T^L\ \mathbb E e^{-L\operatorname{Im}\alpha\, W},
$$
左边取 Schatten 范数。下段的指数矩保证截断到有限个荷后在复紧集按此范数收敛。用 $L$ 个因子的迹 Hölder 及 $W$ 对称性得 (3)。整个计算不需要 $V_j$ 本身的解析性。

将总虚角 $-\mathrm i s/\sqrt L$ 均摊到每一层间，取普通自旋积分的绝对值，有
$$
        \mathbb E e^{sW/\sqrt L}
             \le \exp\big(\beta V(\cosh(s/L^{3/2})-1)\big).
$$
确实虚角后仅平面内的点积实部改变，系数增量为 $\beta(\cosh(s/L^{3/2})-1)$，逐键点积至多一。等式中所用的配分表示可先对实角取 Fourier 展开，每条键系数为圆周指数核的非负系数，复紧集绝对可和。故 $|s|\le L^{3/2}/2$ 时
$$
   \mathbb E e^{sW/\sqrt L}
       \le 1+|s|\sqrt{K/L}\,\big(\mathbb E e^{2|s||W|/\sqrt L}\big)^{1/2}
       \le 1+C|s|\sqrt{K/L}\ e^{C s^2}.
$$
又 $K/L\le\beta$，见[实角 Hessian (3)](scale.md#用最小格频读零场二次矩)。于是当 $|\operatorname{Im}t|\le c_0 R_L$，$c_0$ 足够小，(3) 右边一致有界。Cauchy 给任意实点及固定整数 $m\ge1$ 上的
$$
                         |H_e^{(m)}(t)|\le C_m R_L^{-m}.             \tag{4}
$$
上界对全部允许的层乘子一致。

## 一次转动产生非负磁窗

现在在 $V_j$ 中取 $F_j$ 乘上 $e^{\mathrm i uY_g}$ 在本层的因子。置
$$
             Z=\frac1{V\sqrt b}\sum_{j,x\text{ 在层 }j}
                                        g_j^2 P_E s_x .
$$
令 $v\in E$，$e=v/|v|$，$t=|v|$，零点任取 $e$。则
$$
       H_e(t)=
          \mathbb E\left[e^{\mathrm i u(Y_g+v\cdot Z)}
                             \prod_j F_j\right]
                + O\left(|u| |v|^2/\sqrt L\right).                  \tag{5}
$$
确实转动后的 $Y_g$ 中常数项和一次项正是式中两项，余项权重逐点至多 $C |v|^2/(V\sqrt{Lb})$。因原零场点积二点非负，余项的二阶范数至多 $C |v|^2/\sqrt L$。对于 $Z$ 的每个单位分量，方差至少 $c^2/N$，只需取旋转和平移对称给出的零频贡献。关键是出现的权重为 $g_j^2$。于是由[任意非负磁窗的半径负矩 (1)](../../../ising-to-o-n/work/non-gaussianity/cascade/radius.md#磁窗向量长度在半个球面维数以下的全部负矩)，
$$
                  \mathbb E|Z|^{-\alpha}\le C_\alpha,\qquad
                           0<\alpha<\min(k,(N-1)/2).               \tag{6}
$$
此处只在原有限零场铁磁图上用这一输入，未对插入 $F_j$ 后的复测度使用小值估计。

## 消去低阶误差

给定目标 $\gamma$，取 (6) 中 $\alpha>\gamma$，再取固定 $m$ 充分大使 $\alpha m/(\alpha+m)>\gamma$。取 $E$ 的单位球内实光滑径向权 $w$，积分一，所有正次至 $m-1$ 次的矩为零。可由一个光滑径向小球密度作不同尺度的有限线性组合，Vandermonde 系统消去所需各阶，允许有符号。

把 (5) 用 $A^{-k}w(v/A)$ 积分。左边以原点为中心沿径向作 Taylor，各个正次到 $m-1$ 次均消失，因为 (4) 的同一方向导数系数只依赖方向，径向积分中的相应次矩可全部置零，包括奇次。余项由 (4) 控制。右边只留下 $\widehat w(Au Z)$ 乘模至多一的量。故
$$
           |H_e(0)|\le C\left[(A/R_L)^m+
                    (1+|u|A)^{-\alpha}+|u| A^2/\sqrt L\right],
$$
第二项用 (6) 和 Fourier 快速衰减。取
$$
           A=R_L(1+|u|R_L)^{-\alpha/(\alpha+m)}
$$
即得 (1)。最后令 $F_j=e^{-\mathrm i u f_j}$。用 $(\sin x/x)^2$ 的常数倍在 $|x|\le1$ 上盖住一，按其有界紧支 Fourier 变换对 $|u|\le 2/r$ 的 (1) 积分并乘 $C r$。主项可先取 $\gamma=\eta<1$，得到 (2)。
