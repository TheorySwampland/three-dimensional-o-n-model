# 在空间块内平滑位移，吸收全部大谱

**研究推导，待复核。** 取[测地平方配对](geodesic.md)，仍在三维格点图上。通过条件 Gibbs 律下切向量场的热流和预解算子，直接用加权散度平方控制全部大谱。正反两向相加后，保留低谱的平方误差，再对截断位置积分。下文不需要先对矩阵导数作估计，也没有未截断的谱尾。尚须改善位移本身的四次量。

## 结论

为使两份作用的 Hessian 均有局部性，保留[两端全部外接段](../centerstep/dissipation.md#结论)，只改 $O(S)$ 条接入边。$S$ 为截面点数。也允许一般度数有界的三维最近邻子图，两张零场图同顶点，边强介于零和固定上界 $\beta$ 之间，至多 $O(S)$ 条边不同。$N\ge3$。令 $x,y=T(x)$ 为两图间的乘积球面测地平方配对。按[逐点微分](geodesic.md#正则性与逐点微分)的平行标架，记
$$
 \begin{gathered}
    p_i=\log_{x_i}y_i,\quad s_i=|p_i|,\quad t_i=\tan(s_i/2),
                   \qquad D=U+U^{-1}-2I,\\
    X=S+\mathbb E\sum_i t_i^2,\qquad
    Y=S+\mathbb E\sum_i t_i^4 .
 \end{gathered}
$$
此处 $\log_{x_i}$ 是球面指数映射的短弧逆，$p$ 是在第一端读出的位移。$U$ 是对混合 Hessian 作对称归一后的导数，$D$ 为非负矩阵。则
$$
 \boxed{\qquad
       \mathbb E\operatorname{Tr}\min(D^2,D)
                       \le C_{\beta,N} X^{3/5}Y^{2/5}.
       \qquad}                                                       \tag{1}
$$
最小值按谱函数。更具体地，写 $\mathcal D=\mathbb E\operatorname{Tr}D$，对 $0<u\le1$ 有
$$
           F(u):=\mathbb E\operatorname{Tr}(D\mathbf1_{D>u})
           \le C_{\beta,N} X^{3/5}Y^{2/5}u^{-2/5}.                   \tag{2}
$$
所以若 $\mathcal D$ 是二次位移的主要量级而 $Y=o(X)$，则这份导数代价在 $U$ 趋近单位阵的谱段上集中。

## 原位移的两个等式

两端密度写作 $e^{-V_0},e^{-V_1}$，相对于乘积均匀球面。各 $V_b$ 是有界度的单边光滑函数之和。令
$$
                       K=(N-2)I+\nabla^2 V_0 .
$$
第一项是乘积球面的 Ricci 张量。上面列的边强条件给 $\|K\|_{\rm op}\le C_{\beta,N}$。矩阵只在同点和近邻可能非零，一阶协变导数也只读这些局部变量。

成本正则性和逐点分部用[测地平方估计](geodesic.md#分部权的抵消)。两份对数密度各点的梯度有界，故 $t_i\le C_{\beta,N}$。不接改动边的点可直接用该文 (3)，接改动边的点用有界场及角。于是
$$
        \mathcal D\le C X,\qquad
        \mathbb E\sum_i t_i^2\operatorname{Tr}D_{ii}\le C Y .         \tag{3}
$$
另有
$$
                \left|\mathcal D+\mathbb E\langle p,Kp\rangle\right|
                                            \le C\sqrt{XY}.          \tag{4}
$$
事实上，取该文 (2) 常权一并乘四，对每点有
$$
  4(N-2)\mathbb E t_i^2+\mathbb E(1+t_i^2)\operatorname{Tr}D_{ii}
       =-2\mathbb E\,t_i\,
           e_i\cdot\big[(\nabla V_1(y))_i-(\nabla V_0(x))_i\big]
$$
其中 $e_i=p_i/s_i$，沿短弧平行识别，在零位移处右侧取零。右边用 $V_0$ 代 $V_1$ 的总误差为 $O(S)$。沿各短弧以相同参数展开，梯度差在点 $i$ 为
$(\nabla^2 V_0(x)p)_i+O(\sum_{j=i\text{ 或 }j\sim i} t_j^2)$，因为只读固定邻域，单边三阶导数有界。再用 $2t_i=s_i+O(t_i^3)$、(3) 及
$\mathbb E\sum t_i^3\le\sqrt{XY}$，得 (4)。这里及以下用 $Y\le C X$。

第二个所需的式子为
$$
          \nabla p=D_0^{1/2}(U-I)D_0^{1/2}+D_0-M,                  \tag{5}
$$
其中 $D_0$ 是混合 Hessian 取负，在各点的径横特征值为 $1,s_i/\sin s_i$；$M$ 是纯 Hessian，在各点的径横特征值为 $1,s_i\cot s_i$。确实 $p=-\nabla\phi$，$D_0^{1/2}UD_0^{1/2}=M-\nabla^2\phi$。特别 $D_0^{1/2},D_0,M$ 均一致有界，逐块偏离单位阵至多为 $C t_i^2$。

将 (5) 写成 $Z_0+Z_1$。用
$$
       P_>=\mathbf1_{D>u},\qquad
       P_\le=I-P_>,\qquad
       \mathcal D_>=\mathbb E\operatorname{Tr}D P_>,\qquad
       \mathcal D_\le=\mathcal D-\mathcal D_>.
$$
只将第一项中 $P_>$ 的谱段放入 $Z_1$，其余全部放入 $Z_0$。以 $Z'_0,Z'_1$ 表示在反向配对中用 $U^{-1}$ 同样分解得到的两张表。用 $\|\cdot\|_1$ 表示矩阵迹范数，有
$$
 \begin{split}
    &\mathbb E(\|Z_1\|_1+\|Z'_1\|_1)\le C u^{-1/2}F(u),\\
    &\mathbb E(\|Z_0\|_{\rm HS}^2+\|Z'_0\|_{\rm HS}^2)
            \le 2\mathcal D_\le+\mathbb E\operatorname{Tr}(D^2P_\le)
                       +C\sqrt{XY}.
 \end{split}                                                       \tag{6}
$$
第一行用 $|\lambda-1|+|\lambda^{-1}-1|\le C(\lambda+\lambda^{-1}-2)/\sqrt u$ 于 $P_>$ 谱段。对第二行，先用
$$
   (\lambda-1)^2+(\lambda^{-1}-1)^2
             =2(\lambda+\lambda^{-1}-2)+(\lambda+\lambda^{-1}-2)^2 .
$$
在 $P_\le$ 段有 $\lambda+\lambda^{-1}-2\le1$。令 $Z=(U-I)P_\le$，将左右的 $D_0^{1/2}$ 逐一换成单位阵，差的 Hilbert–Schmidt 范数平方至多为 $C\sum_i t_i^4\operatorname{Tr}(Z^2)_{ii}$。加上 $D_0-M$ 后由 (3) 总误差的平方均值仍至多为 $C Y$。反向同理，展开平方即得 (6)。

## 空间块内的热流

在任一空间块 $B$ 内，固定所有外点，记 $\mu_B$ 为 $e^{-V_0}$ 的条件律。以下内积及积分都用这份条件律。对块内的切向量场 $f$，用 $P_\tau$ 表连接热流，生成元为
$$
          \mathcal L f=\operatorname{Tr}\nabla^2 f-
                                      \nabla_{\nabla_B V_0} f .
$$
这里及本节只在块内求导。流由紧流形上的光滑椭圆方程给出，对称，且负生成元的二次型为 $\int|\nabla f|^2$。乘积联络保持各点切向量分量。固定一个分量 $f_i$，若逐点 $|f_i|\le h$，则对 $0<\tau\le2$，
$$
       |(P_\tau f)_i|\le h,\qquad
       |\nabla(P_\tau f)_i|_{\rm HS}\le C h/\sqrt{\tau}.             \tag{7}
$$
常数与块大小及外部值无关。为见此，记 $u=(P_\tau f)_i$，$L$ 为对应标量生成元。度量相容性给
$$
    (\partial_\tau-L)|u|^2=-2|\nabla u|^2,\qquad
    (\partial_\tau-L)|\nabla u|^2
                  \le C(|\nabla u|^2+|u|^2).
$$
第二式将 $\nabla$ 与 $\mathcal L$ 作交换。二阶主项给 $-2|\nabla^2u|^2$。交换中的输入 Ricci 张量及 $\nabla_B^2 V_0$ 都有一致的算子范数界。输出丛曲率平行，且只在两输入方向都属第 $i$ 个球面时可能非零，所以含它的梯度项只涉及固定维数，漂移项也只涉及 $|(\nabla_B V_0)_i|\le C$。更具体地，按正交标架将 $\nabla_j$ 与 $\sum_k\nabla_{kk}$ 交换，除 Ricci 项外只余输出曲率作用在 $\nabla_k u$ 的二倍和及曲率导数项，后者为零；与漂移交换再多一个输出曲率作用在 $u$ 上。故得所列不等式。对第一式及 $\tau|\nabla u|^2+C_1|u|^2-C_2\tau h^2$ 分别用最大值原理即得 (7)。

取 $K_B$ 为 $K$ 在块内的主子阵。对任意光滑切向量场 $v$，有
$$
        \int\big[|\nabla v|^2+\langle v,K_B v\rangle\big]\ge0 .       \tag{8}
$$
事实上加权散度平方积分等于
$\int[\operatorname{Tr}((\nabla v)^2)+\langle v,K_B v\rangle]$，由两次分部及 Ricci 交换公式得到。迹项至多为梯度的 Hilbert–Schmidt 范数平方。

固定 $\lambda>\sup\|K_B\|_{\rm op}+1$，在条件律的向量场空间置
$$
       A=\lambda I-\mathcal L,\qquad
       J=\lambda I-K_B,\qquad g=A^{-1}J f .
$$
由 (8)，$0\prec J\preceq A$，故用条件 $L^2$ 内积有
$$
       (g,Ag)=(Jf,A^{-1}Jf)\le (f,Jf).                             \tag{9}
$$
若 $|f_i|\le h$，则 $|(Jf)_i|\le C h$，因为 $J$ 每一块行只涉及有界多个点。将 $g$ 写成 $\int_0^\infty e^{-\lambda\tau}P_\tau(Jf)d\tau$。用 (7)，在 $\tau>1$ 时只对最后一段长度一作梯度估计，得
$$
             \sup\|\nabla g\|_{\rm op}\le
             \sup\|\nabla g\|_{\rm HS}\le C h\sqrt{|B|}.           \tag{10}
$$
分解 $\nabla f=A_0+A_1$，不要求两部分都是梯度。对 $(f,Jf)=(f,Ag)$ 分部，以 Young 估计 $\lambda(f,g)$ 及 $A_0$ 与 $\nabla g$ 的内积，对 $A_1$ 用迹范数配 (10)，则
$$
    (f,Jf)\le \tfrac12\big(\lambda(f,f)+
                \int\|A_0\|_{\rm HS}^2+(g,Ag)\big)
                      + C h\sqrt{|B|}\int\|A_1\|_1 .
$$
按 (9) 吸收一半，并消去 $\lambda(f,f)$，得到
$$
     \boxed{\qquad
     -(f,K_B f)\le\int\|A_0\|_{\rm HS}^2
                       +C h\sqrt{|B|}\int\|A_1\|_1 .
           \qquad}                                                \tag{11}
$$
这里保留第一项精确系数一。该分部只要求 $f$ 有弱一阶导数平方可积，特别适用于下面的 Lipschitz 截断。

## 分块及吸收

取整数 $R\ge1$，在格点上作平方和为一的光滑截断族 $\chi_b$，每个支撑在边长 $2R+1$ 的块 $B_b$ 中，各块重数有界，近邻差至多 $C/R$。例如在间隔 $R$ 的立方格中心放逐坐标线性帐篷函数的乘积，再逐点除以它们的平方和开方。限制到图内保留这些性质。先将 $p_i$ 沿切空间的径向投到半径 $h$ 球内，记为 $\bar p_i$。则
$$
 \left|\mathbb E\langle p,Kp\rangle
       -\sum_b\mathbb E\langle\chi_b\bar p,K_{B_b}\chi_b\bar p\rangle
       \right|\le C(Y/h^2+X/R^2).
                                                                    \tag{12}
$$
确实，截短只影响至少一端有 $|p_i|\ge h$ 的项，该项中两模长的乘积至多为 $(|p_i|^4+|p_j|^4)/h^2$。在分块误差中，对角项全消，异点项只多一个
$1-\sum_b\chi_b(i)\chi_b(j)=\frac12\sum_b(\chi_b(i)-\chi_b(j))^2$
因子，因此得到二次的 $R^{-2}$ 代价。

在块 $B_b$ 中固定外部，用 $f=\chi_b\bar p$。内外条件只改变积分律，$\nabla f$ 正是对应列在块内的微分。径向投影在每个切空间的微分为收缩，且与平行移动相容。取 $P_b$ 为限制至块内的正交投影，则
$$
        \nabla f=\chi_b L Z_0 P_b+\chi_b L Z_1 P_b ,
$$
其中 $L$ 是投影到半径 $h$ 球上的分块微分，范数至多一，左侧输出只保留本块。由平方和为一，
$$
        \sum_b\mathbb E\|\chi_b L Z_0 P_b\|_{\rm HS}^2
                           \le\mathbb E\|Z_0\|_{\rm HS}^2 .
$$
对另一项，按 $Z_1$ 的正负部分分别取迹得
$$
        \sum_b\|\chi_b L Z_1 P_b\|_1
            \le\sum_b\operatorname{Tr}P_b |Z_1| P_b
            \le C\|Z_1\|_1 .
$$
在 (11) 中分别使用这两个部分，按外部再平均，遍加所有块。对反向输运重复同样操作，将两份上界相加。由 (4)、(6)、(12) 得
$$
 \begin{split}
      2\mathcal D\le {}&
         2\mathcal D_\le+\mathbb E\operatorname{Tr}(D^2 P_\le)
          +C[\sqrt{XY}+Y/h^2+X/R^2]\\
          &+\frac{C h R^{3/2}}{\sqrt u}\,F(u) .
 \end{split}                                                       \tag{13}
$$
取 $h=c_0\sqrt{u} R^{-3/2}$，$c_0$ 固定且充分小，使末行系数至多为一。因 $\mathcal D-\mathcal D_\le=F(u)$ 且 $\mathbb E\operatorname{Tr}(D^2P_\le)\le\int_0^u F(t)\,dt$，得到
$$
           F(u)\le\int_0^u F(t)\,dt
                          +C[\sqrt{XY}+Y R^3/u+X/R^2] .
$$
若 $uX\ge Y$，取 $R=\lceil(u X/Y)^{1/5}\rceil$，则方括号至多为 $C X^{3/5}Y^{2/5}u^{-2/5}$。若 $uX<Y$，直接用 $F(u)\le C X$ 也给出
$$
           F(u)\le\int_0^u F(t)\,dt+C X^{3/5}Y^{2/5}u^{-2/5}.
$$
对 $e^{-u}\int_0^u F(t)\,dt$ 求导，利用 $u^{-2/5}$ 在零点可积，得到 (2)。最后 $\mathbb E\operatorname{Tr}\min(D^2,D)=\int_0^1 F(t)\,dt$，证得 (1)。

## 对交比的限制

在[连续插值](geodesic.md#交比)中，令插值参数在两端及接入处取固定值，在公共段用长度 $L$ 的线性斜坡。保留外接段时在各自外接部分继续取相应常值，交换及不交换恰好生成两份交叉图。用 (1) 得
$$
                q\le C(S/L+X^{3/5}Y^{2/5}).
$$
还可在任意一段长度 $w$ 的内带作线性斜坡。保留[能量差 (5)](../centerstep/arc.md#权和真实能量)的梯度项中原来的 $|d_i\cdot d_j|$，它至多为 $(t_i^2+t_j^2)/2$。以 $X_b$ 表该带及其相邻一层的 $\sum_i\mathbb E t_i^2$，以 $Y_b$ 表相应四次和，$P_b$ 投至该带。于是
$$
          q\le C\left(w^{-2}X_b+Y_b+
                  \mathbb E\operatorname{Tr}P_b\min(D^2,D)\right).
$$
在公共段以同一宽度取至少 $c L/w$ 个重数有界的带，$1\le w\le c_1 L$，再使用全图 (1)，得到
$$
         Lq\le C\left(X/w+w X^{3/5}Y^{2/5}\right).
$$
取 $w$ 为 $(X/Y)^{1/5}$ 的整数近似，限制到上述区间，得
$$
        \boxed{\qquad
                  Lq\le C\big(X/L+X^{4/5}Y^{1/5}\big).
                \qquad}                                             \tag{14}
$$
当公共段和外接段长宽均为 $O(L)$，$S\asymp L^2$，且有[中心异常的交比](../centerstep/posterior.md#保留对数交比所需的投影距离) $q\ge c L\log L$，则 $X\le C L^3$，故 (14) 要求
$$
                    X^{4}Y\ge c' L^{10}\log^{5} L .
$$
特别，若 $X=O(L^2\log L)$，就必须有 $Y\ge c'' L^2\log L$，也就是位移达到固定正门槛的点数期望至少为这一量级。这里没有证明 $X$ 有这个上界，也未排除大位移所占的比例。
