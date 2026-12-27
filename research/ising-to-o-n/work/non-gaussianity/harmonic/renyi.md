# 任意总精度的匹配高斯似然幂

**研究推导，待复核。** 在[真面给定的薄层](../fock/layer.md)之后，直接对同协方差高斯参考下的 Rényi 积分作[间隔回填](../matched/entropy.md#把间隔填回)。要点是改用白化信号在高斯先验下的预测协方差作参数。热流的对数 Hessian 有下界，从而对幂积分**取对数以后**仍可倒推导数。这也适用于预先给定一张真面。下文的正矩、负矩均允许普通磁二点平方迹发散。

## 结论

三维最近邻零场单位球面，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取指定的周期热力学极限。用[宽二荷纪录的普通核上界](../twoplane/regular.md#结论)，只要求所需固定倍数的盒上
$$
   G(i,j)/g_R\le C (R/(1+|i-j|_\infty))^\rho,\qquad
           3/2<\rho<2,\qquad \alpha=7/3-\rho .
$$
$U$ 表固定倍数盒内所有 $\sqrt{2/(R^3g_R)}\,s_i$ 的全部实色，$A=\mathbb E UU^{\mathsf T}$。令 $\mathcal H$ 为平凡资料，或者一张整坐标面及其外半空间的全部真自旋，盒在另一开侧，距面至少 $bR$，$0<b\le1$。分别记 $b_0=0$ 或 $b^{-\rho}$。

取[有限步自适应线性报告](../posterior/prediction.md#有限总精度)，测量可用 $\mathcal H$，总精度至多 $TI$，$T\ge1$。$P$ 为包含 $\mathcal H$ 的真实记录律，$Q^0$ 保留 $\mathcal H$ 的边缘而把输入换成独立的 $\mathcal N(0,A)$ 后使用同一方案。记 $L=dP/dQ^0$。有
$$
   \boxed{\qquad
      \log\int L^{1+\sigma}\,dQ^0
       \le C\sigma\big(T^{\,1+\rho(1+1/\alpha)}+T b_0\big),
               \qquad 0\le\sigma\le c T^{-1/\alpha}.
      \qquad}                                                      \tag{1}
$$
不需 W。对固定 $T,b$，还存在 $q>0$ 使 $\int L^{-q}\,dQ^0$ 一致有界。常数只用固定几何、分量数及普通核上界的参数。

在有真面时另可用 $Q^*$，其中给定 $\mathcal H$ 后的参考输入改成
$$
        \mathcal N(m,A-B),\qquad
        m=\mathbb E[U\mid\mathcal H],\quad B=\mathbb E mm^{\mathsf T}.
$$
无真面时置 $Q^*=Q^0$。对固定 $T,b$ 有 $r>0$ 使
$$
   \boxed{\quad
       \int\left[(dP/dQ^*)^{1+r}+(dP/dQ^*)^{-r}\right]dQ^*\le C_{T,b}.
       \quad}                                                      \tag{2}
$$
若另有磁场自身方差归一的 Wick 反设 W，则沿宽纪录
$$
       \|dP/dQ^*-1\|_{1+r,Q^*}+\|dQ^*/dP-1\|_{1+r,P}
                           \longrightarrow0                       \tag{3}
$$
于充分小的固定 $r>0$。上述固定精度结论均对所许方案一致。$Q^0$ 同 $Q^*$ 在有真面时应分开。

## 转成热流

先取任意有限维有界信号 $U$，中心协方差为 $A$，可预给任意 $\mathcal H$。信号总均值为零。令 $\Theta\succeq0$，只读一次 $\Theta^{1/2}U+Z$，噪声为独立标准高斯。取 $p>1$，记 $f(\Theta)=\log\int L^p\,dQ^0$。在 $A$ 的像上工作，写
$$
       X=A^{-1/2}U,\qquad
       M=I-(I+A^{1/2}\Theta A^{1/2})^{-1},\qquad R_0=I-M .
$$
在参考先验下 $X$ 的后验协方差为 $R_0$，后验均值 $Y$ 服从 $\mathcal N(0,M)$。以 $\gamma_C$ 表协方差 $C$ 的中心高斯，$\phi_C$ 表其非退化时的密度。若 $\xi$ 是给定 $\mathcal H$ 后 $X$ 的真实条件律，则
$$
    H(y)=\int\frac{\phi_{R_0}(x-y)}{\phi_I(x)}\,d\xi(x),
       \qquad e^{f(\Theta)}=\mathbb E_{\mathcal H}
                                       \int H(y)^p\,d\gamma_M(y).
                                                                    \tag{4}
$$
这是高斯条件密度与原密度之比，适用于奇异的 $\xi$。$\log H$ 除了 $-y^{\mathsf T}R_0^{-1}y/2$ 和常数，是线性指数积分的对数，故
$$
                L_2:=\nabla^2\log H\succeq -R_0^{-1}.
$$

取 $\Theta=\Theta_0+uD$，$D\succeq0$。设 $J=A^{1/2}D A^{1/2}$，则
$$
              E=M'=R_0 J R_0,\qquad M''=-2E R_0^{-1}E .
$$
令 $\mathbb E_*$ 为 (4) 中乘 $H^p$ 后归一的联合期望，写 $v=\nabla\log H,\ V=v^{\mathsf T}E v,\ c_p=p(p-1)/2$。有
$$
 \begin{aligned}
 f'&=c_p\mathbb E_* V ,\\
 f''&=c_p\mathbb E_*\left[
       \operatorname{tr}(E L_2 E L_2)
         +2(p-1)v^{\mathsf T}E L_2 E v +v^{\mathsf T} M'' v\right]
                          +c_p^2\operatorname{Var}_*(V).           \tag{5}
 \end{aligned}
$$
确实对 $\int F(y)\,d\gamma_M$ 的导数在被积函数上作用
$\mathcal D=\partial_u+\operatorname{tr}(E\nabla^2)/2$。有 $\mathcal D H=0$，$\mathcal D\log H=-V/2$，$\mathcal D v=-L_2 E v$。故 $\mathcal D H^p=c_p H^p V$。再用积法则于 $H^p V$，两次对数求导的平方项合成 (5) 的方差。固定维数和信号上界后可在积分内求导，$H$ 是有界位移的高斯核积分，对数导数由多项式控制。若 $M$ 退化，先将 $\Theta_0$ 加小的正标量矩阵再取极限。

用 $L_2$ 的下界以及 $a=\|J^{1/2}(I+A^{1/2}\Theta_0 A^{1/2})^{-1}J^{1/2}\|_{\rm op}$，得到
$$
   \boxed{\qquad
      f'\ge0,\qquad f''\ge-\frac{2pa}{1+a u} f' .
        \qquad}                                                     \tag{6}
$$
确实 $\|R_0^{-1/2}E R_0^{-1/2}\|_{\rm op}=a/(1+a u)$。这一步适用于任意 $p>1$。特别 $(1+a u)^{2p} f'(u)$ 不减。只在正半定方向用此结论。

## 留有间隔的各组

回到真实自旋。在 $T\le t\le2T$ 取 $l=c_1T^{-1/\alpha}$，$c_1$ 充分小。按[间隔回填](../matched/entropy.md#把间隔填回)，沿第一轴每 $\lfloor lR\rfloor$ 层分组，有预给真面时以其法向作第一轴。删去每组起始处比例 $\delta$ 的层，向上取整，$0<\delta<1/4$。随机平移分组，把删掉位置的投影记为 $D$。$\delta\lfloor lR\rfloor<2$ 时不删，取 $D=0$。

先处理有删层的情形。给定一种平移，保留至多 $C/l$ 个组。在保留坐标上令 $Q_0$ 为 $\mathcal H$ 的边缘乘各组无条件匹配高斯之积，$Q$ 为 $\mathcal H$ 的边缘乘保留集的联合匹配高斯。令 $P_0$ 为保留集和 $\mathcal H$ 的真实联合律。对 $0<\sigma\le c_2 l$ 有
$$
     \log\int(dP_0/dQ_0)^{1+\sigma}\,dQ_0
        \le C \sigma\big(l^{-1}+T(\delta l)^{-\rho}+T b_0\big).
                                                                    \tag{7}
$$
事实上逐个组读出精度 $t$ 的报告。设 $q_j$ 为给定已知资料及以前各组报告后该组真实密度相对于本组匹配高斯的比。用层间间隙内距本组至少 $\delta lR/8$ 的整坐标面给出相应半空间的真自旋，即可生成全部先前资料。第一组在有预给真面时用该面本身，无预给时可直接取无条件估计。由条件 Jensen 和[真面给定的薄层 (3)](../fock/layer.md#结论)，
$$
      \log\mathbb E_{P_0} q_j
           \le C + Ct l (\delta l)^{-\rho}
$$
于非第一组，第一组用 $C+Ct l b_0$。真面取在空带内，可以在固定倍数盒上同时使用反射估计。$dP_0/dQ_0=\prod_j q_j$，$\sigma$ 乘组数不超过一。按真实律对乘积的 $\sigma$ 次幂用 Hölder 即得 (7)。

在保留集上写 $C_0,C$ 为 $Q_0,Q$ 的报告协方差，仅在本段用这两个字母表示矩阵。令 $D_1=C_0^{-1/2} C C_0^{-1/2}$。有 $I\preceq C_0\preceq2I$，$D_1\succeq I/2$，且
$$
             \|D_1-I\|_{\rm HS}^2\lesssim T^2 l^{3-2\rho}.
$$
第一项用单组行和 $\lesssim l$。最后一项只算不同组间的二点平方。对距离为 $sR$ 量级的两点，首点须在原分组的边界层宽 $O(sR)$ 以内，故位置体积至多 $C\min(1,s/l)s^3$，位置用 $R^{-3}$ 倍计数测度。乘 $C s^{-2\rho}$ 后按二进尺度求和，有所给上界。于是对 $0\le v\le1/2$，
$$
 \log\mathbb E_{Q_0}(dQ_0/dQ)^v
    =\tfrac12\sum_{\lambda\in{\rm spec}(D_1)}
               \{v\log\lambda-\log(1+v-v/\lambda)\}
              \lesssim v T^2 l^{3-2\rho}.                           \tag{8}
$$
括号在一附近二阶消失，一以上远处由 $v\log\lambda$ 控制。把 (7) 改成相对于 $Q$，只须在原积分中乘 $(dQ_0/dQ)^\sigma$。取 Hölder 指数 $(1+8\sigma)/(1+\sigma)$ 及其共轭，后者乘 $\sigma$ 小于 $1/2$。将 (7) 的 $c_2$ 缩小固定倍，用 $T^2 l^{3-2\rho}\lesssim T l^{-\rho}$，得到
$$
         f(t(I-D))\le C\sigma T\big((\delta l)^{-\rho}+b_0\big),
                          \qquad p=1+\sigma .                      \tag{9}
$$
上式中 $f$ 仍是联合匹配所给的量。若因取整而未删层，由 $I+t A\succeq I$ 及真实高斯混合的 Jensen，直接与白噪声比较得 $f(tI)\le C\sigma T\operatorname{tr}A$。这里 $\|U\|^2=\operatorname{tr}A\lesssim R^\rho$ 确定，$R\lesssim1/(\delta l)$，所以 (9) 也成立。

## 由删层精度回到全精度

写 $F(t)=f(tI)$。在 (6) 用 $\Theta_0=t(I-D)$，$0\le u\le t$，$a$ 有常数上界，故
$$
   F(t)-f(t(I-D))
       \le \partial_D f(tI)
                \int_0^t\left(\frac{1+a t}{1+a u}\right)^{2p}\,du
       \le C T^2 \partial_D f(tI).
$$
末步用 $\sigma\lesssim T^{-1}$，积分至多 $t(1+a t)^{2p-1}$。对分组平移平均，每点的删去概率至多 $2\delta$。终点方向导数线性且在正方向非负，所以
$$
          F(t)\le C\sigma T((\delta l)^{-\rho}+b_0)
                                              +C\delta T^2 F'(t).
$$
沿标量精度从 $t$ 再行进 $h\le T$，此时 (6) 中 $a\le1/t$，故 $F'(t)\le C h^{-1}F(t+h)$。取 $\delta=c_3 h/T^2$，使末项至多 $\tfrac12 F(t+h)$。从 $T$ 开始依次用 $h_j=T/(2j^2)$，总增量小于 $T$。对每个固定 $R$，$F$ 在此紧区间有界，迭代后余项趋零。按 $2^{-j}$ 求和得到 (1)。较低精度或自适应方案均从最大精度的一次报告通过[同一模拟核](../posterior/prediction.md#一个强观测可以模拟整个试验)产生，条件 Jensen 即可。

## 逆矩与真面预测

先对 $Q^0$ 作逆矩估计。将 $2T$ 和 $T$ 处的高斯参考分别白化，从较强的报告降到较弱的报告时，在 $A$ 的特征基中，有效相关系数平方至多
$$
         s^2=\frac{1+2T\|A\|_{\rm op}}{2+2T\|A\|_{\rm op}}<1 .
$$
用 $\|A\|_{\rm op}$ 的统一上界即可。取固定 $0<z<1-s^2$，$q>0$ 充分小使 $s^2\le(1-z)/(1+q)$。在给定 $\mathcal H$ 后用[高斯反向超收缩](../transport/density.md#把分母从匹配高斯换成真报告)，得到
$$
    \int L_T^{-q}dQ_T^0(\cdot\mid\mathcal H)
       \le \left(\int L_{2T}^{\,z}dQ_{2T}^0(\cdot\mid\mathcal H)\right)^{-q/z}.
$$
各坐标额外的衰减用 Jensen。条件下 $L_{2T}$ 一次积分仍为一，按 Hölder 右侧至多是该密度的 $1+\sigma$ 次积分的 $q(1-z)/(z\sigma)$ 次幂。用 (1) 取 $\sigma>0$，将 $q$ 缩小使此幂至多一，便可对真面平均。

再比较 $Q^0,Q^*$。仍只需在精度 $T$ 的整盒报告比较。首先
$$
                 \mathbb E\exp(c_{T,b}\|m\|^2)\le C_{T,b}.         \tag{10}
$$
确实，给定真面的相对 $Q^0$ 的真实报告熵至少为
$\tfrac12 T m^{\mathsf T}(I+TA)^{-1}m$，取线性熵测试即可。把该熵乘 $\sigma$ 取指数，用条件 Jensen 和 (1) 得到 (10)。由反射，$B$ 为跨面协方差，$\operatorname{tr}B\lesssim b^{-\rho}$。

在 $Q^0$ 的白化单位下，$Q^*$ 条件均值为 $\sqrt T(I+TA)^{-1/2}m$，条件协方差为
$$
        I-T(I+TA)^{-1/2}B(I+TA)^{-1/2}.
$$
后者的谱在 $[(1+T\|A\|_{\rm op})^{-1},1]$。其与单位阵之差的迹范数有界。设 $g=dQ^*/dQ^0$，由高斯积分和 (10)，$g$ 在 $Q^0$ 下的 $1+\eta$ 和 $-\eta$ 次矩同时有界，$\eta>0$ 充分小。具体地，每个本征值 $\lambda$ 及该方向均值 $w$ 对 $\log\int g^a\,dQ^0(\cdot\mid\mathcal H)$ 的贡献为
$$
      \tfrac12\left[(1-a)\log\lambda-\log(a+(1-a)\lambda)
                 +\frac{a(a-1)w^2}{a+(1-a)\lambda}\right].
$$
在两种 $a$ 下均至多 $C_T\eta(|1-\lambda|+w^2)$。于是用 Hölder 控制 $Q^0$ 下的 $L^{1+r} g^{-r}$ 和 $L^{-r} g^{1+r}$，即得 (2)。再作任意允许的后处理仍成立。

在 W 下，已知[无条件匹配](../matched/channel.md#宽纪录上的整盒磁报告)及[真面预测匹配](../matched/plane.md#报告的条件律)在整盒报告上给出总变差趋零。比较两种方向的密度时，一次范数误差都等于两倍总变差。将 (2) 的 $r$ 缩小一次，由插值即得 (3)。
