# 线性漂移在每个固定磁阶上的消失

**R43，固定共形聚点上的推导，待复核。** 对[光滑表的 Casimir 势](../modulus/casimir.md) $H$，给出一个逐阶恒等式。它使[线性漂移的维三系数](../modulus/driftindex.md#正负号和实际系数)在磁场的每一阶 Appell 投影中都为零。证明不要求闭合根已有局部势。最后恢复整份维三读数还需要另一个条件，不能把有限阶消失直接当成漂移为零。

## 在真场上加确定测试

用上述光滑表 $T$、字母律 $q$、$h\in\mathcal S_p(q)$、$p>1$、$\mathcal U$ 及
$$
       H=\sum_c (CT_c)\mathcal U h_c+
         \sum_{l\ne0,c,d}[T_c,T_{l,d}]_C\mathcal U(\nabla_{l,d}h_c).
$$
空间维数三，磁量纲 $\Delta$，各测试可带两种实色。记对物理场的平移为 $\tau_y$，对磁场加光滑紧支确定函数 $\psi$ 表 $\Phi(f)$ 换为 $\Phi(f)+\int \psi f$。令
$$
          M_F(\psi)=E[F(\Phi+\psi)],\qquad
          m_{F,n}(x_1,\ldots,x_n)=
           \left.\frac{\delta^n M_F}{\delta\psi(x_1)\cdots\delta\psi(x_n)}
                                                         \right|_{\psi=0}.
$$
这里 $F$ 取 $H$ 或它的局部层，导数按固定的颜色取。$m_{H,n}$ 是 Schwartz 核，平移积分
$$
        b_n(x_1,\ldots,x_n)=
           \int_{\mathbb R^3}m_{H,n}(x_1-y,\ldots,x_n-y)\,dy
                                                                    \tag{1}
$$
只依赖相对坐标，在其中也是 Schwartz 核。

理由是对支在整数半宽 $r$ 的字母函数，任意固定阶的加法导数只微分相应的单格概率。每次微分至多给固定个光滑窗，乘在原字母概率上的导数比有任意固定矩，见[局部微分的层上盖](../modulus/casimir.md#有限改写与光滑性)。核的空间导数同样只换这些窗的导数。$\mathcal U(\nabla_{l,d}h_c)$ 在第 $r$ 层仅 $|l|_\infty\le r$ 出现。所有位置和、共形生成元显式坐标及 Schwartz 半范数只多付固定个半径幂。对固定 $\psi$，只有碰到它的有限格胞改变，改后条件概率与原概率的比有固定上界。这里没有用平移后的真场律对原律绝对连续。

## 先取空间总差再取平均

写 $\mathcal H_T h$ 为[同外两份场的总改字费](../weakform/path.md#同外磁场上的总改字费)，在这里取
$$
             W(\psi)=E[\mathcal H_T h(\Phi+\psi,\Phi)] .
$$
即使 $\Phi+\psi$ 的场律未受支配，此式仍可用[固定有限盒的表达 (2)](../modulus/casimir.md#有限改写与光滑性)定义。选一只覆盖 $\psi$ 支撑并预留单位格相位的整盒，给定场后在盒外共用私有数，内部字母概率比只需该盒的正底，故闭路恒等式和上述矩上盖均可用。改变盒大小不影响取值。按所有 $g$ 在恒等变换附近，$\psi^g$ 有共同的紧支撑。对右侧同时搬动两份场，有限个有变化的位置仍可先补参考字母。故[Casimir 的局部乘积证明](../modulus/casimir.md#得到真正的势)给
$$
             C_\psi W(\psi)=
                 \int_{\mathbb R^3}\{M_H(\tau_y\psi)-M_H(0)\}\,dy . \tag{2}
$$
左边生成元以质量 $\Delta$ 作用于确定函数，使用了 $\Phi^g$ 的分布不变性。右边对每层只有支撑能碰到 $\psi$ 的平移参与；它们的体积至多为固定半径幂。按层可在任意固定支撑和有限维光滑参数下逐阶微分。

记 $a_n$ 是 $W$ 在零点的 $n$ 阶核，$n\ge1$。它平移不变，在相对坐标中光滑快速衰减。具体地，在有限盒式里把第一枚微分落在某一格。该格的字母改写差恰是 $h_c$ 的相应平移，因该格必在所选盒内。其它微分或再落在同一个概率上，或作用于 $\mathcal U h_c$。在第一格为中心的第 $r$ 层，第二类位置都在半宽 $r$ 内，每个固定阶改字仍有固定费用。把第一格的所有平移与相位拼成全空间积分，按 (1) 的论证得到所述快速衰减。特别地，此处不需要把参考补字的体积代价放到 $n$ 个变量的共同直径上。

## 每个角形状的积分

令
$$
        D_*=\sum_j x_j\cdot\nabla_{x_j}+n(3-\Delta),
$$
$M_{ab}$ 为全部位置的共同转动微分。则
$$
         \boxed{\qquad b_n=
              \left(D_*^2-3D_*-\sum_{a<b} M_{ab}^2\right)a_n .
                           \qquad}                                \tag{3}
$$
确实，对每个生成向量场 $Y$，$n$ 阶确定函数项中每一腿按 $Y\cdot\nabla+\Delta\,\operatorname{div}Y/3$ 变化。分部积分给核上负的同一算子，量纲换成 $3-\Delta$。二阶 Casimir 用对称乘积，两负号消去。对位置微分的常规向量场约定 $[P_i,K_i]=2D_*$，这里 $P_i,K_i$ 均在所有核变量上求和。$P_i a_n=0$ 由平移不变性得到，故 $-\sum(P_iK_i+K_iP_i)/2$ 留下 $-3D_*$。这解释了本式一次项与[作用于场函数的式子](../modulus/casimir.md#记号和结论)符号相反。

例如取 $n\ge2$ 及任意不全为零的形状 $y=(y_2,\ldots,y_n)$，可有部分点重合。对旋转取 Haar 概率平均，则
$$
      \int_0^\infty t^{n(3-\Delta)}
          \int_{SO(3)} b_n(0,t R y)\,dR\,\frac{dt}{t}=0 .           \tag{4}
$$
转动项平均为零，径向算子 $D_*$ 是在 $t^{n(3-\Delta)}$ 权下的全导数。原点处的正幂及无穷远的快速衰减使两端项为零。

更一般地，令 $K_n$ 是平移旋转不变的温和分布，次数 $3-n\Delta$ 齐次。以下以斜线表示在相对坐标中配对，亦即平移不变的分布按第一点的 Lebesgue 测度分解后，取余下的分布。由 (1)、(3)，
$$
      \boxed{\quad
        \langle K_n,m_{H,n}\rangle
             =\langle K_n,b_n\rangle_{\!/\mathrm{平移}}=0 .
             \quad}                                                \tag{5}
$$
因为相对变量的维数为 $3(n-1)$，$D_*$ 转移到 $K_n$ 只剩系数
$n(3-\Delta)-3(n-1)-(3-n\Delta)=0$。分布版无需将 $K_n$ 的奇性逐处当作可积函数。$n=1$ 时该量纲下平移不变的分布本身为零。

## 一份维三标记

取真实能量三标量初级 $Z$，写 $\lambda_Z(F)=\langle Z,j_3 F\rangle$。在有界支撑上即把 $Z$ 放在无穷远点，再用球面芽配对。令
$$
          \kappa_{Z,n}=
             \operatorname{cum}(Z(\infty),\Phi(x_1),\ldots,\Phi(x_n)).
$$
这里按一份 $Z$、任意固定颜色的磁窗用通常矩累积量计算，不对 $Z(\infty)$ 单独取普通期望空间里的点值。含 $Z$ 的每项都用 $\lambda_Z$ 解释。由[有限带的球面芽表示](../modulus/hole.md#固定小球中的精确代表)及磁窗矩，$\kappa_{Z,n}$ 是温和分布。事实上窗全在半径 $R\ge1$ 的球内时，$\lambda_Z$ 在每个固定 $L^s$、$s>1$ 上代价至多 $C_s R^3$；普通磁窗的每个固定矩由二点和 Wick 界控制，故只付固定半径幂。用单位格光滑分割及每格内部的 Fourier 展开即可对一般 Schwartz 测试求和。平移和转动不变性由标量初级性得到，整体齐次次数为 $3-n\Delta$，由磁窗的尺度律和 $\lambda_Z(F(\Phi^{t,1}))=e^{3t}\lambda_Z(F)$ 得到。于是对每个 $n$，
$$
           \boxed{\quad
           \lambda_{Z,n}(H):=
             \frac{1}{n!}\sum_{\rm 颜色}
                  \langle\kappa_{Z,n},m_{H,n}\rangle=0 .
                  \quad}                                           \tag{6}
$$

对普通局部磁多项式 $F$，确有
$$
                         \lambda_Z(F)=\sum_{n\ge1}\lambda_{Z,n}(F).
                                                                    \tag{7}
$$
这是有限和。对单项式展开矩与累积量的关系，先指定与 $Z$ 同组的 $n$ 条磁腿，其余腿的所有分拆求和回到普通矩，恰为 (7) 的各项。这也就是相对于真实磁矩的 Appell 分解。

## 没有把逐阶恒等式换成无条件恢复

若对某一平滑表上的 $H$ 有磁多项式 $F_k$ 使
$$
  \lambda_Z(F_k)\longrightarrow\lambda_Z(H),\qquad
  \lambda_{Z,n}(F_k)\longrightarrow\lambda_{Z,n}(H)\quad(n\text{ 固定}),\qquad
  \lim_{N\to\infty}\limsup_{k\to\infty}
        \left|\sum_{n>N}\lambda_{Z,n}(F_k)\right|=0 ,
                                                                    \tag{8}
$$
则 $\lambda_Z(H)=0$。此处尾和保留符号。对一组基的 $Z$ 这样做，可用[漂移系数 (5)](../modulus/driftindex.md#正负号和实际系数)消去仿射项。仅有逐阶逼近不足以得到 (8) 末项。

具体地，对一枚指数窗 $F=e^{it\Phi(f)}$，放在 (7) 右侧的是
$$
            E[e^{it\Phi(f)}]\ \sum_{n\ge1}\frac{(it)^n}{n!}
                      \operatorname{cum}(Z(\infty),\Phi(f)^{[n]}) .
$$
方括号表示重复 $n$ 枚。级数只在原点附近自动给出
$\lambda_Z(e^{it\Phi(f)})/E[e^{it\Phi(f)}]$。若分母的一枚零点没有被分子抵消，半径有限。即使某个 $t$ 可以单独用全纯延拓恢复读数，仍需说明如何在全部空间层和各个不同源窗上共同恢复，才能从 (6) 推回整份 $H$。此处没有采用这样的假定。
