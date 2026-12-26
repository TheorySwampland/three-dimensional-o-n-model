# 固定真子块后随空间方向变化的压强梯度

**研究推导，待复核。** 本页取[撤场方向](../blocktilt/profile.md#条件律和结论)的极限次序。三维最近邻零场单位球面，$N\ge3$ 固定，W 和可积二荷纪录，先在偶周期磁化率阈值取该温度的周期热力学极限，再送格距，最后送场强 $t\to\infty$。这里允许任意含至少两根实轴的真子块，不要求其有角关联单调性。结论中的点态等式来自已知振幅和有界相对熵，本文没有将它延至格距与极点场强同时取限。

## 设置和结论

取闭立方体 $D$，光滑非负紧支 $F$，在 $D$ 内部严格正，盒外零，归一化 $G(F,F)=1$。写
$$
       p=G*F,\quad \pi(dx)=F(x)p(x)\,dx,\quad
       P h=\frac{G*(Fh)}p,\quad
       K(h,k)=\langle h,P k\rangle_\pi .
$$
$G$ 是[磁张量联合极限](../frequency/residual.md#等式)中的正 Yukawa 混合。取前 $k$ 色，$2\le k<N$，其中第一色记作 $X$，其余 $k-1$ 根横轴记作 $\mathbf Y$。磁窗 $X_h$ 指 $X(Fh)$，格点单位为 $\sqrt2/(R^3\sqrt{g_R})$，$\mathbf Y$ 同理。条件资料为全部块外坐标，有限图中块内是以实际半径计算的 $O(k)$ 模型。以 $\widehat{\mathbb E}$ 表块内的零场条件期望。先按[共同条件律](../blocktilt/profile.md#条件律和结论)取格距极限，保留所需资料和条件律。以 $tX_1$ 真实场所给的资料律抽表，固定后计算
$$
             A_t(g,\mathbf h)=t^{-2}
               \log\widehat{\mathbb E}\exp\{t(X_g+\mathbf Y_{\mathbf h})\}.
$$
$g,\mathbf h$ 均为 $D$ 上的连续窗，$\mathbf Y_{\mathbf h}$ 是各横轴读数之和。记 $\mathcal U$ 为逐点满足 $\Re g>|\Im\mathbf h|$ 的复锥。

对固定有限组窗及其线性组合，在 $\mathcal U$ 上按全纯紧收敛拓扑取 $A_t$ 的任一极限 $A$。在可数稠密窗族上可共同取，实窗上用同一连续延拓。则逐样本，对任意实 $g>0$ 及实 $\mathbf h$ 有
$$
 \boxed{\qquad
  D A(g,\mathbf h)[w,\mathbf v]=
       \int (m_0 w+\mathbf m\cdot\mathbf v)\,d\pi,\qquad
                    m_0^2+|\mathbf m|^2=1\quad\pi\text{ 几乎处处}.
       \qquad}                                                       \tag{1}
$$
$m_0,\mathbf m$ 是随输入改变的密度。沿实窗的任意固定有限组参数，它们在每个有限 $L^p(\pi)$ 中均光滑。特别对 $g>0$，
$$
 \boxed{\quad
        A(g,0)=\int g\,d\pi,\qquad
        \partial_2^2 A(g,0)[\mathbf h,\mathbf h]
                  =\sum_{j=1}^{k-1}\langle h_j,T_g h_j\rangle_\pi,
          \qquad T_g=(L+M_g)^{-1},\quad L=P^{-1}-I .
           \quad}                                                    \tag{2}
$$
$P$ 为非负自伴 Markov 核且单射，逆按无界算子理解，$M_g$ 为乘法。前一等式也可由[同一取限次序的换场](../blocktilt/dose.md#一张振幅表)得到。

## 一个共同的正规族

在格点上用[实场锥定理](../../continuity/cone-source.md#实铁磁图)于 $O(k)$ 的条件图。零源点可加微小的同向尾后取极限。以下把 $A_t$ 和各导数也用来表示相应的格点值。记
$$
         J_t=1+t^{-1}\widehat{\mathbb E}_{t} X_1 ,
$$
下标 $t$ 表条件图在 $tX_1$ 场下。$J_t\ge1$。由物理磁场的高斯极限及条件 Jensen，对 $t\ge1$ 有
$$
       \sup_t\limsup_R\mathbb E_t e^{C J_t}<\infty
                      \qquad(C>0).
$$
在[条件压强的正规性](profile.md#条件压强的正规性)中，复窗取实部、实向量源逐点对齐、同轴用常数窗放大及 Lee–Yang 乘积的凹性都适用于任意 $k$。对齐只须在实色展开中把每条源路两端的内积用两模之积上控。因此 $\Re A_t(g,\mathbf h)\lesssim(1+\|g\|_\infty+\|\mathbf h\|_\infty)^2 J_t$。在 $(1,0)$ 对数取实，介于零和 $C J_t$ 之间。沿锥内圆盘链得正规性与局部各阶方向导数界，常数乘 $J_t$，方向取单位一致范数。先固定 $t$ 时，条件磁矩及指数的格距极限由物理磁场高矩、实指数和共同条件律传递，所得正规族与上节定义相同。再送 $t$ 即得紧性及所需共同极限。

## 每一组新源都保持同一模长

固定实 $g>0,\mathbf h$。设 $\mu$ 为零场共同极限，$Q_t$ 为原倾斜 $tX_1$ 的资料边缘。保持 $Q_t$，改按 $t(X_g+\mathbf Y_{\mathbf h})$ 的条件律补齐，得到 $\eta_t$。由条件 Jensen 有 $\mathsf D(Q_t\mid Q_0)\le t^2/2$，而
$$
   \mathsf D(\eta_t\mid\mu)=\mathsf D(Q_t\mid Q_0)
      + t^2\mathbb E_{Q_t}
              \{D A_t(g,\mathbf h)[g,\mathbf h]-A_t(g,\mathbf h)\}
                         =O_{g,\mathbf h}(t^2)
$$
由正规性界。故[有界熵的模长 (3)](../blocktilt/profile.md#能量空间及有界熵的长度)适用。在任一聚点中，块内实际磁场除以 $t$ 的极限是随机能量函数 $H$，有 $|H|=p$ 几乎处处。该结论只须使用资料中可见的块投影减 $k I/N$ 的张量及块外磁平方；余项在 $t^2$ 单位的消失使用[球冠估计](../blocktilt/cap.md#结论)。

给定资料，$t^{-1}(X_w+\mathbf Y_{\mathbf v})$ 的条件均值为 $D A_t(g,\mathbf h)[w,\mathbf v]$，条件方差为相应二次导数除以 $t^2$，故在均值下趋零。于是 $A$ 的梯度密度为 $H/p$，得 (1)。先取可数稠密的输入和探针。任意实输入用一致逼近，在对偶范数下导数连续，故密度在 $L^1(\pi)$ 连续，单位长度也随之传递。

沿有限多个实参数，梯度是以有界测度为值的光滑函数，值全在 $L^1(\pi)$，该子空间按变差范数闭。又其密度在 $L^\infty$ 中一致有界。因此在 $L^p$ 中有任意固定阶的连续导数。具体地，对 $j$ 阶导数在任意参数紧集上取误差 $O(l^M)$ 的有限差分，步长 $l$，由一维插值及逐坐标应用可取任意固定 $M$，误差按 $L^1$ 计算。差分本身的 $L^\infty$ 界为 $C_{j,M}l^{-j}$。比较 $l$ 与 $l/2$ 的差分并插值，在 $L^p$ 中的差至多为 $C_{j,M} l^{M/p-j(1-1/p)}$。取 $M>j(p-1)$，沿二进步长一致收敛。用 $L^1$ 下的导数积分式即得 $L^p$ 中的同一式。这允许逐次微分 (1)。

## 对齐时的导数和预解式

在 $(1,0)$ 的纵向导数为 $w\mapsto\int w\,d\pi$，由物理磁场高斯平移后除以 $t$ 即知。沿常数纵窗的实凸函数 $A(u,0)$，由 (1) 导数至多一，故 $u\ge1$ 时导数只能为一。由实解析延拓至 $u>0$。实轴有 $0\le A(u,0)\le u A(1,0)$ 于 $0<u<1$，所以截距为零。用任意正 $g$，以 $(1,0)$ 的切平面得 $A(g,0)\ge\int g\,d\pi$。由 (1) 从充分小正常数窗积分至 $g$ 得反向。故 $m_0=1,\mathbf m=0$ 于 $(g,0)$。

二次横向导数由块内绕第一轴的正交对称性在各横轴相同，混色为零，单轴记为 $T_g$。此处先定义为二次型。有限图它是条件横磁协方差，核逐项非负，由横轴符号的零场 Ising 表示即可。转动恒等式给 $T_g(g,w)=\int w\,d\pi$，故由二点的加权平方平均得 $0\preceq T_g\preceq M_{1/g}$。原场 $g=1$ 处 $T_1=P$。确实，条件横磁均值零，任意单窗的条件四阶累积量等于 $t^{-2}$ 乘相应压强四阶导数，均值绝对值 $O(t^{-2})$。物理磁场在每个固定 $t$ 的格距极限恰为高斯，故该窗条件方差的方差趋零，均值为 $K(h,h)$。极化即得。

在 $(g,u h)$ 只动一根横轴，对 (1) 微分两次，得
$$
       -\partial_w T_g(h,h)=\int w\,(T_g h)^2\,d\pi .
$$
这里横向梯度的一次项是 $T_g h$，纵向梯度的二次项配 $w$ 为 $\partial_w T_g(h,h)/2$。沿 $g_s=1+s(g-1)$ 极化得 $\dot T_{g_s}=-T_{g_s} M_{g-1} T_{g_s}$。先在连续窗下积分，以上一致算子界延至 $L^2$。任意两个解之差的算子范数至多为自身范数积分的固定倍数，故唯一。初值 $P$ 给 (2) 的显式解。$P$ 的单射性用 $G$ 的正 Fourier 密度和 $F$ 在盒内严格正。

## 同时改变多个横轴

取 $\mathbf q=(q_1,\ldots,q_{k-1})$，每个 $q_i=P h_i$，$h_i$ 实连续。置 $R_g=L+M_g$。则
$$
       C_g(\mathbf q)=-\partial_2^4 A(g,0)[R_g\mathbf q]^4,\qquad
 \boxed{\qquad
      C_g(\mathbf q)-3\int g |\mathbf q|^4\,d\pi
                       \ \text{与 }g\text{ 无关}.
            \qquad}                                                 \tag{3}
$$
此处 $R_g q_i=h_i+(g-1)q_i$ 连续。取 $\mathbf k=R_g\mathbf q$，在 $(g,u\mathbf k)$ 的梯度中写
$$
       m_0=1-\tfrac12u^2|\mathbf q|^2+u^4 a+O(u^6),\qquad
       \mathbf m=u\mathbf q+u^3\mathbf b+O(u^5).
$$
由 (1) 有 $a+\mathbf q\cdot\mathbf b=-|\mathbf q|^4/8$。与 $w$ 配对，第一项为四次压力系数在固定 $\mathbf k$ 下的纵向导数，第二项为同一系数更换 $\mathbf k$ 所得的导数，方向是 $w\mathbf q$。于是 $\partial_w C_g(\mathbf q)=3\int w|\mathbf q|^4\,d\pi$，即得 (3)。

$k=2$ 时，[实角与纯虚角](hyperbolic.md)在极点剂量上已有同一四次恒等式。这里的优势是 (3) 允许两根横轴取空间形状不同的输入，因而可读出[两条指定路的交换量](vector.md)，并可在实域对 (1) 取更高阶导数。

## 沿当前磁化方向的整条直线

(1) 还决定任意非共线源处的纵向改动。写拉丁粗体 $\mathbf a=(g,\mathbf h)$，$\mathbf n=(m_0,\mathbf m)$。将 $A$ 和各导数延拓到有界可测源，要求 $\operatorname{ess\,inf}g>0$。记 $S_{\mathbf a}$ 为全 Hessian。则对任意有界实 $w$，只要 $\mathbf a+w\mathbf n$ 仍满足上述正性，就有
$$
 \boxed{\begin{aligned}
    A(\mathbf a+w\mathbf n)&=A(\mathbf a)+\int w\,d\pi,\qquad
       \nabla A(\mathbf a+w\mathbf n)=\mathbf n,\\
    0\preceq S_{\mathbf a}&\preceq M_{m_0/g}\otimes I_k,\\
    S_{\mathbf a+w\mathbf n}
       &= S_{\mathbf a}^{1/2}
             \big(I+S_{\mathbf a}^{1/2}M_w S_{\mathbf a}^{1/2}\big)^{-1}
                                                            S_{\mathbf a}^{1/2}.
 \end{aligned}}                                                      \tag{4}
$$
第一行的梯度都以 $\pi$ 为参考。乘法窗 $w$ 对所有颜色相同。

先由 (1) 知 $A$ 在实输入上对 $L^1(\pi)$ 为一 Lipschitz。对有界可测源及有限个方向取一致有界且按 $L^1$ 收敛的连续逼近，第一分量留统一正下界。可在共同复小圆盘上使用已有的正规界，因而实参数下的一致极限也按上述方向取任意固定阶导数。对方向导数仅在基点换成近似时，收敛还可对单位一致范数的探针取上确界：用实参数有限差分，固定步长时由 Lipschitz 界控制误差，最后送步长至零。这也给梯度密度的 $L^1$ 收敛。换探针本身用 (1)；按同样方式反复差分可处理高阶导数。故有界可测输入的梯度仍为单位向量，沿有限参数的密度光滑性仍成立。

$w\ge0$ 时，凸性切线给第一行等式的下界，Lipschitz 给上界。旧梯度因此也为新点的支撑泛函，用可微性即得梯度不变。一般 $w$ 先加正部，再沿负部的相反方向用此式及实解析延拓。所用中间源逐点是起终两份之一。由此得到第一行，并有 $S_{\mathbf a}[w\mathbf n,\mathbf v]=0$。

对该零等式沿任意有界 $\mathbf v$ 微分，得
$$
      (D S_{\mathbf a})[w\mathbf n,\mathbf v,\mathbf v]
                        =-\int w|S_{\mathbf a}\mathbf v|^2\,d\pi ,
$$
其中 $S_{\mathbf a}\mathbf v$ 先理解为 $\mathbf n$ 沿 $\mathbf v$ 的 $L^2$ 导数。确实零等式也写作 $\int w\,\mathbf n\cdot\partial_{\mathbf v}\mathbf n=0$，只需已证的密度微分。沿 $\mathbf a+s\mathbf n$ 取 $F(s)=S_{\mathbf a+s\mathbf n}[\mathbf v,\mathbf v]$，则 $F\ge0,\ F'\le-F^2/\|\mathbf v\|_2^2$。在 $-\delta\le s\le0$ 积分，$0<\delta<\operatorname{ess\,inf}g$，得 $F(0)\le\|\mathbf v\|_2^2/\delta$。故 Hessian 给出有界非负自伴算子，在所用紧线段上一致有界。

沿 $\mathbf a+s w\mathbf n$ 极化上面的微分式，便和 (2) 同样得到 (4) 末行。逆在整条线段上存在，因为只要 $I+s S_{\mathbf a}^{1/2}M_w S_{\mathbf a}^{1/2}$ 严格正，解就等于显式公式。若在首次边界趋于零，令 $B=S_{\mathbf a}^{1/2}M_w S_{\mathbf a}^{1/2}$，则
$$
       B(I+sB)^{-1} B
         = S_{\mathbf a}^{1/2}M_w S_{\mathbf a+s w\mathbf n}
                                  M_w S_{\mathbf a}^{1/2}
$$
左边按谱演算范数发散，右边有界，矛盾。

最后 $m_0\ge0$，因在有限图给定第一色绝对值和其余坐标后，第一色符号为非负场铁磁 Ising。令 $w=-g/(m_0+\epsilon)$，$\epsilon>0$，则新源第一色仍有严格正下界。因此 $S_{\mathbf a}^{1/2}M_{g/(m_0+\epsilon)} S_{\mathbf a}^{1/2}\preceq I$。交换两因子再令 $\epsilon\downarrow0$ 给出 (4) 第二行。
