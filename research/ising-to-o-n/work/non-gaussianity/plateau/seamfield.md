# 用实横场保留割缝每一侧的双荷稳定性

**研究推导，待复核。** 有限零场铁磁单位球面模型，固定 $N\ge2$。将图分为两个内部连通的部分，割缝为两部分间的全部边。允许偶周期立方体按两张半整数面分割。以下另给一种[割缝非负记录](edgeplane.md#割缝内积)，使固定整张缝后各侧仍满足球面 Lee–Yang 定理。

## 平面副本与实高斯变量

写 $s=(X,Y,u)$，$z=X+\mathrm iY$，$u\in\mathbb R^{N-2}$。对强度 $J_e>0$ 的每条缝边 $e=xy$，$x$ 在左侧，$y$ 在右侧。取每边独立的标准实高斯向量 $\xi_e\in\mathbb R^{N-2}$，有
$$
 \begin{aligned}
 e^{J_e s_x\cdot s_y}
     &=\mathbb E_{\xi_e} W_e(x)W_e(y)
          \sum_{m^+,m^-\ge0}
           \frac{(J_e/2)^{m^++m^-}}{m^+!m^-!}
                 z_x^{m^+}\bar z_x^{m^-}\bar z_y^{m^+} z_y^{m^-},\\
 W_e(x)&=\exp\!\left(\sqrt{J_e}\,\xi_e\cdot u_x
                                      -\tfrac12 J_e|u_x|^2\right).
 \end{aligned}                                                       \tag{1}
$$
这里 $W_e(y)$ 用同一 $\xi_e$。以 $\lambda=(\xi,m)$ 记全部缝上资料，$d\omega(\lambda)$ 是高斯乘积测度乘各副本表的系数，再除以全图配分。各侧分别保留内部原作用、每条缝边在该侧的 $W_e$ 和全部平面标签，不再归一。记
$$
            k(\lambda)=\sum_e(m_e^--m_e^+).
$$
在左侧再放 $k\ge0$ 枚 $z$ 窗，在右侧放同样数量的 $\bar z$ 窗，分别得两侧积分 $a_\lambda(f_1,\ldots,f_k)$ 与 $b_\lambda(g_1,\ldots,g_k)$。只有 $k(\lambda)=k$ 有贡献，两积分相乘再对 $\omega$ 积分即为原图相应矩。每个 $f_i,g_j$ 均非负时两份积分均非负。事实上固定该侧的全部 $u$，给剩余平面各自的半径，角度 Fourier 系数及荷矩非负。若各窗非零且内部正边连通，则配平时积分严格正。有限图上所有展开均绝对收敛，先对极角取模、再积 $\xi_e$ 即得。

镜射对称时，若 $g_i$ 是左窗的镜像，便有 $b_\lambda(g_1,\ldots,g_k)=a_\lambda(f_1,\ldots,f_k)$。因此[整缝平方根距离](edgeplane.md#体积窗的整缝比较)和[同点的加权比较](edgeplane.md#同点二荷的加权比较)都保持，求和改用 $\omega$ 积分。多张平行缝也可独立按 (1) 拆开。具有给定边界资料的带仍有同号及异号平面源的稳定性。

## 每张缝的二荷锥

给定 $\lambda$，各侧都只多了**实横场、半负定横向二次作用和一批固定的平面荷标签**。按[定向作用 (2)–(3)](../../continuity/cone-source.md#两个独立荷源及定向作用)，平面双荷源的配分有稳定逼近。固定标签用偏导及零点特化保留稳定性。特别地，当 $k(\lambda)=2$，$A(f,g)=a_\lambda(f,g)$ 满足
$$
   \boxed{\quad
        A(f,f)A(h,h)\le A(f,h)^2
                       \qquad(f\text{ 任意实窗},\ h\ge0).
    \quad}                                                          \tag{2}
$$
右侧积分同理。确实只加新的左侧正源 $v$，配分因总荷成为 $A(v,v)/2$。令 $v=f+t h$，$h$ 严格正时由稳定性及实系数只有实根，再逼近一般 $h$。因此对 $h\ge0$ 非零，$A$ 在 $A(f,h)=0$ 的子空间半负定，矩阵至多有一个正特征值。所有两两不同的点也满足 $A(i,j)\ge\sqrt{A(i,i)A(j,j)}$。

(2) 给出一个在合并缝资料时有方向的等式。写
$$
        M_A(f)=\frac{A(f,h)}{A(h,h)},\qquad
        D_A(f)=M_A(f)^2-\frac{A(f,f)}{A(h,h)}\ge0 .
$$
若 $\bar A=\int A\,d\pi(A)$ 为非负混合，$d\nu=A(h,h)d\pi/\bar A(h,h)$，则
$$
             D_{\bar A}(f)
                    =\mathbb E_\nu D_A(f)
                              -\operatorname{Var}_\nu M_A(f).     \tag{3}
$$
只需有相应的可积性及正分母，式子通过展开平方得到。若 $\bar A$ 来自把一部分缝资料重新积掉并在另一处仍有固定荷的正系统，则 (2) 也适用于 $\bar A$。一般非负混合不自动保留至多一个正特征值。

## 均匀删掉过量副本

以 $d\mathbb P_0(\lambda)=a_\lambda(\varnothing)b_\lambda(\varnothing)\mathbf1_{\{k(\lambda)=0\}}d\omega(\lambda)$ 为真空缝概率。在这份平衡表上置
$$
          m=\sum_e m_e^-,\qquad
          A_I(f_1,\ldots,f_k)
            =\frac{a_{\lambda+I}(f_1,\ldots,f_k)}{a_\lambda(\varnothing)},
$$
其中 $I=(e_1,\ldots,e_k)$ 是缝边的有序表，$\lambda+I$ 在每个指定处增加一枚负副本，允许重复。$B_I$ 类似。写
$$
     Z_k(\lambda;f,g)=
       \frac{1}{(m+1)\cdots(m+k)}
       \sum_{|I|=k}\left(\prod_{\ell=1}^k J_{e_\ell}/2\right)
                     A_I(f,\ldots,f)\,B_I(g,\ldots,g).
$$
则对任意非负 $f,g$ 有
$$
      \boxed{\quad
          \langle z_f^k\bar z_g^k\rangle
                        =\mathbb E_0 Z_k,\qquad
          Z_k\le(k!)^2\,\frac{(m+1)^k}{(m+1)\cdots(m+k)}\,Z_1^k .
       \quad}                                                       \tag{4}
$$
第一式也允许在两端按标签换成不同窗。为证，从有 $k$ 份过量负副本的两侧乘积读数出发，按顺序在全部负副本中均匀无放回选出 $k$ 枚。给定其所在边表 $I$，选取概率的分子为各处下降阶乘的乘积，分母为 $(m+1)\cdots(m+k)$，其中 $m$ 为未被选出的负副本总数。分子与原图展开的负副本阶乘约掉，回到平衡表，只留下给出的缝边强度。$\xi$ 未变。实际上 $Z_k$ 是按此规则删选后，所得未归一资料关于 $\mathbb P_0$ 的密度。

在平衡表的左侧积分中，固定新正源为 $f$，对新负源在所列缝边的左端逐次微分。相应配分在双荷轴上稳定，且在零点等于 $a_\lambda(\varnothing)$。故同号导数逐次比较给
$$
                 \frac{A_I(f,\ldots,f)}{k!}
                       \le\prod_{\ell=1}^k A_{e_\ell}(f).
$$
阶乘来自配平所需正源的指数。右侧同理，相乘求和给 (4)。特别 $Z_2\le4 Z_1^2$，常数不依赖缝面积。这里没有假定 $Z_1$ 在扩大割缝时一致平方可积。

## 任意两枚指定负副本

对于平衡背景 $\lambda$，定义 $\mathcal G_\lambda(p,q)$ 为左侧新增 $z_p,\bar z_q$ 后相对 $a_\lambda(\varnothing)$ 的矩。则 $A_e(f)=\mathcal G_\lambda(f,x_e)$，其中 $x_e$ 为左端点。对任意两边 $e,l$，固定两枚负副本后的型 $A_{e,l}$ 还满足
$$
    \boxed{\quad
       2A_e(f)A_l(f)-A_{e,l}(f,f)\ge0
                                           \qquad(f\text{ 实}).
    \quad}                                                          \tag{5}
$$
使用[同号三阶符号](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)，在原有标签及 $\xi$ 的背景下同样成立。说明适用性。引入正、负源变量列，负源取负倒数后齐次稳定的逼近由[全标号多仿式](../reconnect/exchange.md#全体标号的齐次多仿式)给出，任一格点可用任意多枚重复同位标签。固定背景先作正负偏导，净荷零使齐次化次数不变。原配分的常数项为正，故对数的低次导数可在零源处取限。对数配分沿正源 $f,f$、负源 $x_e,x_l$ 取四次导数非正，展开就是 (5)。该论证只用标号配平和稳定性，不要求固定资料之后有全体 $O(N)$ 对称。

各项是逐份缝资料的比较。要把两条真实臂的长段费用交给 (4) 的单臂密度，还需要控制该密度的尾与相关性。只比较相邻两层的平方根距离不能替代这一步。
