# 极点尺度的横向磁核在平方范数下保持不变

**研究推导，待复核。** 对任意固定有限 $N\ge3$，在[主磁窗](../largefield/row.md#结论)的可积二荷纪录和 W 下，沿主窗加极点尺度实场。下面把[横向平方和上界](../larger/transverse.md#结论)加强为整张二点矩阵的 Hilbert–Schmidt 收敛。没有使用两块振幅格条件。有限图版只要求初图端点密度的平方一致可积。

## 一张有限图上的比较

取有限零场铁磁图的单位球面自旋，允许把确定半径吸收到非负边强与磁窗中。记 $X_i=\sqrt2s_i^1$，$Y_i=\sqrt2s_i^2$，$z_i=(X_i+\mathrm iY_i)/\sqrt2$。给定非负窗 $f$，取 $M=X_f=\sum_i f_iX_i$，$\mathbb E M^2=1$，写
$$
    \eta^4=1-\mathbb E M^4/3,\qquad
    G_t(i,j)=\langle Y_iY_j\rangle_t,\qquad
    C_t(i,j)=\operatorname{Cov}_t(X_i,X_j),\qquad G=G_0 .
$$
期望 $\langle\cdot\rangle_t$ 按 $e^{tM}$ 倾斜归一。取 $\eta>0$。定义
$$
   h_i=(G f)_i,\qquad
   B_{ij}=h_i h_j-\tfrac12\langle z_i z_j\bar z_f^2\rangle_0 .
$$
由[两对的正性](../summable/average.md#两对变量的正性)，$B$ 是半正定矩阵，且 $0\le B_{ij}\le h_i h_j$。上界用零场平面荷矩非负。又 $B(f,f)=\eta^4$。由[单窗比较 (1)](../continuation/decay/one.md#只用一窗的四阶亏损控制另一窗)，
$$
           B(g,g)\le51\eta^2 G(g,g)\qquad(g\ge0).                 \tag{1}
$$

固定 $L<\infty$。当 $|t|\eta\le L$ 时，对任意非负窗 $g$ 有
$$
 \boxed{\qquad
   |(G_t-G)(g,g)|+|(C_t-G)(g,g)|
      \le C_L t^2\eta\sqrt{B(g,g)G(g,g)} .
        \qquad}                                                    \tag{2}
$$
比直接从 (1) 代入得到的界多保留了一个 $B$ 因子。这个因子可以在端点对上整体求和。

只需 $t>0$。写 $R_t=G_t-C_t$，$U_t=G_t+C_t$。由[横向平方和的三阶微分式 (3)–(7)](../larger/transverse.md#第三阶符号的微分式)，
$$
 \begin{gathered}
     0\preceq R_t\preceq G_t,\qquad
     G_t(g,g)\le C_L G(g,g),\qquad
     |\partial_t R_t(g,g)|\le 2 R_t(g,g)/t,\\
     \partial_t C_t(g,g)=-R_t(g,g)/t-D_g R_t(f,g),\\
     |D_g R_t(f,g)|\le
       2\sqrt{R_t(f,g)/t}\sqrt{-\kappa_t(X_g,Y_g,Y_g)} .
 \end{gathered}
$$
$D_g$ 沿 $X_g$ 增场，$\kappa_t$ 是三阶累积量。零处展开给 $\lim_{t\downarrow0}R_t(g,g)/t^2=B(g,g)$，这是用 $X,Y$ 共同旋转，或在 $-\partial_{p_g}^2\log\langle e^{z_p+\bar z_q}\rangle$ 取 $p=q=tf/\sqrt2$ 的二次项。于是
$$
        R_t(g,g)\le t^2 B(g,g),\qquad
        0\le R_t(f,g)\le t^2\eta^2 \sqrt{B(g,g)} .                 \tag{3}
$$
前式用 $t^{-2}R_t(g,g)$ 单调，该项微分式对任意实 $g$ 成立，故前式也允许带号窗，后式用 $R_t$ 的逐项非负和 Cauchy。

为保留所需的幂，再用[两种独立荷源 (2)–(3)](../continuation/decay/one.md#两种荷源独立变化)。记
$$
 L_0(p,q)=\log\langle e^{z_p+\bar z_q}\rangle_0,\quad
 H=-\partial_{p_g}^2 L_0=R_t(g,g)/2,\qquad
 J=\partial_{p_g}\partial_{q_g}L_0=U_t(g,g)/2
$$
在 $p=q=tf/\sqrt2$ 处取值。则
$$
   0\le\partial_{p_g}^3 L_0\le6H^{3/2},\qquad
             \partial_{p_g}\partial_{q_g}^2 L_0\ge-2J\sqrt H .
$$
第二式直接在引文 (3) 的 $s=0$ 比较二次项。由两组交换对称，
$$
  0\le -\kappa_t(X_g,Y_g,Y_g)
       =\frac{\partial_{p_g}^3 L_0-\partial_{p_g}\partial_{q_g}^2 L_0}{\sqrt2}
       \le C\, G_t(g,g)\sqrt{R_t(g,g)} .
$$
代回微分式并用 (3)，有
$$
 |\partial_t C_t(g,g)|
       \le t B(g,g)+C_Lt\eta\sqrt{B(g,g)G(g,g)} .
$$
按 (1) 吸收首项，积分，再用 (3) 控制横纵差，得到 (2)。

## 大矩阵元的行集合

取端点概率 $\pi_i=f_i h_i$，以下只在 $\pi$ 的支撑上工作。置
$$
     K(i,j)=\frac{G(i,j)}{h_i h_j},\qquad
     K_t(i,j)=\frac{G_t(i,j)}{h_i h_j},\qquad
     S(i,j)=\frac{B_{ij}}{h_i h_j} .
$$
用 $\|\cdot\|_2$ 表示 $L^2(\pi\otimes\pi)$，也是以 $\pi$ 作参考测度的核的 Hilbert–Schmidt 范数。$K$ 即初图桥两端相对独立边缘的密度。设沿有限图列 $\eta\to0$，且 $K^2$ 一致可积。则
$$
    \boxed{\quad \|S\|_2=o(\eta^2).\quad}                            \tag{4}
$$
确实 $0\le S\le1$，$\int S\,d\pi^{\otimes2}=\eta^4$。$S$ 半正定且对任意非负 $u$ 有
$$
   (u,Su)_\pi\le 51\eta^2(u,Ku)_\pi
$$
由 (1) 取 $g_i=f_i u_i$ 得出。

固定 $0<\delta<1$。在当前剩余点集中，对每个点 $i$ 看行集合 $T_i=\{j:S(i,j)>\delta\}$。只要还有非空行，选取 $\pi(T_i)$ 最大的行，将 $T=T_i$ 整个取走，再继续。对依次取走的不交集合，写 $m_T=\pi(T)$。每步消去的有向点对总质量至多为 $2m_T^2$，因为取走的每个点在当前集合的行、列质量均不超过 $m_T$。另一方面，由 $S$ 的 Gram 表示及 $S(i,i)\le1$，
$$
    \delta^2 m_T^2\le
       (\mathbf1_T,S\mathbf1_T)_\pi
     \le 51\eta^2 (\mathbf1_T,K\mathbf1_T)_\pi
     \le 51\eta^2 m_T
                \left(\int_{T^2}K^2\,d\pi^{\otimes2}\right)^{1/2}.
$$
令 $E=\bigcup_T T^2$，由第一式及 $S$ 的总质量得 $\pi^{\otimes2}(E)=\sum_T m_T^2\le\eta^4/\delta^2$。因而
$$
   \pi^{\otimes2}\{S>\delta\}
     \le 2\sum_T m_T^2
     \le 2\cdot51^2\eta^4\delta^{-4}
               \int_E K^2\,d\pi^{\otimes2}=o_\delta(\eta^4).
$$
在 $S\le\delta$ 上用 $S^2\le\delta S$，令 $\delta\downarrow0$ 得 (4)。只计算每行的上界会漏掉平方一致可积条件给出的小量。选取不交的整行集合后，其平方区域只在最后合并一次。

若另有 $\|K\|_q\le C_q$ 对某个固定 $q>2$ 成立，则对上式中积分用 Hölder，得到
$$
  \pi^{\otimes2}\{S>\delta\}\le 2\pi^{\otimes2}(E)
                         \lesssim_q \eta^{2q}\delta^{-2q}.
$$
取 $\zeta=(2q-4)/(2q-1)$。在 $\eta^\zeta$ 以下用总质量，以上分二进档用尾界，得
$$
                  \|S\|_2^2\lesssim_q\eta^{4+\zeta}.              \tag{5}
$$

## 两次正分解

给定任一实矩阵 $A$ 有表示 $A=\int u\otimes u\,d\lambda(u)$，$\lambda$ 为支在非负向量上的正测度。对核内积写 $\langle H,A\rangle=\sum\pi_i\pi_j H(i,j)A(i,j)$。对 (2) 取 $g_i=f_i u_i$，再用 Cauchy 得
$$
    |\langle K_t-K,A\rangle|
       \le C_L t^2\eta
                   \sqrt{\langle S,A\rangle\langle K,A\rangle}
       \le C_L t^2\eta\,
                   \|S\|_2^{1/2}\|K\|_2^{1/2}\|A\|_2 .            \tag{6}
$$
$K_t$ 与 $K$ 都有此表示。在 $t$ 的图上给定除 $Y$ 的符号外的全部坐标，再抽横向 Ising 符号图的 Edwards–Sokal 边，每个簇 $B'$ 给一列 $u_i=|Y_i|\mathbf1_{\{i\in B'\}}/h_i$，最后对簇求和和平均。见[横向核的非负分解](../larger/transverse.md#用横向核自身作非负分解)。

先取 $A=K_t$ 即有 $\|K_t\|_2\le\|K\|_2+o(1)$。再分别取 $A=K_t,K$ 并相减。纵向差用 (3)，按 $\pi$ 核的半正定序有
$$
       0\preceq\big[R_t(i,j)/(h_i h_j)\big]\preceq t^2 S ,
$$
故其 Hilbert–Schmidt 范数至多 $t^2\|S\|_2$。综上，
$$
 \boxed{\quad
    \sup_{|t|\eta\le L}\left(
          \|K_t-K\|_2+
            \left\|\left[\frac{C_t(i,j)-G(i,j)}{h_i h_j}\right]\right\|_2
                            \right)\longrightarrow0 .
       \quad}                                                       \tag{7}
$$
在 (5) 的条件下，收敛速率是 $O_{L,q}(\eta^{\zeta/8})$。

## 主磁窗及一条新桥

在三维最近邻零场铁磁单位球面模型上，固定有限 $N\ge3$，先取[偶周期磁化率端点](../../continuity/endpoint.md)的偶周期热力学极限。沿 W 及可积二荷纪录的共同子列，取[主磁窗](../continuation/link/response.md) $f=F_R$。在方窗内有 $Gf=\lambda_1 f$，$\lambda_1\asymp R^3g_R$。因 $f_i\asymp 1/(R^3\sqrt{g_R})$，故 $h_i\asymp\sqrt{g_R}$，$\pi_i\asymp R^{-3}$。二荷纪录指数 $1<\rho_0<3/2$ 给[普通核的同一指数](../continuation/space/read.md)，
$$
     K(i,j)\lesssim [R/(1+|i-j|)]^{\rho_0}.
$$
所以可取 $2<q<3/\rho_0$，有 $\|K\|_q=O(1)$。在每个 $R$ 的充分大有限周期图上使用上述比较，再按[有限图对角列](../continuation/trace/posterior.md#单层实验)传递。具体地，$\pi_i=h_i^2/\lambda_1$ 使 (7) 对 $G_t-G$ 的范数恰为原矩阵的 Frobenius 范数除以 $\lambda_1$。

按[真实余表](../continuation/hidden/flow.md#结论)读完强度 $t$ 的全部场路。给定资料 $\mathcal F$ 后新抽一条 $f\to f$ 桥，其端点**未归一**权记作 $W^a_{ij}=f_i f_j V_a(i,j)$。对旧桥平均，
$$
          \mathbb E W^a_{ij}=f_i f_j G_t(i,j)=\pi_i\pi_j K_t(i,j)
$$
由新桥选空轴且可先读旧场路。故哪怕在 $|t|\asymp1/\eta$，平均未归一权相对于原边缘乘积的密度也在平方范数中回到初图。在[已读资料后再作分割](lift.md#结论)时，所需的是单份余图的密度或投影。这里没有将范数移入对 $\mathcal F$ 的期望，也未从磁核的结论推出以 $b_R$ 定标的二荷矩上界。
