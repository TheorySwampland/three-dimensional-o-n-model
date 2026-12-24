# 共用一轴的两份真交在同一小盒内相遇

**研究推导，待复核。** 采用[真交点质量](joint.md)的三维最近邻球面模型、周期磁化率端点 $\beta_*$、W 和可积二荷牛顿纪录，固定有限整数 $N\ge3$。先在有限偶周期图上取三根正交实轴 $X,Y,Z$，各含 $\sqrt2$，按[独立符号](sign.md#两轴的独立符号)分别选边，全图块记为 $C_i,D_i,E_i$，绝对值为 $x_i,y_i,z_i$。块对格点权的质量分别记为 $u_C,v_D,t_E$，如 $u_C(F)=\sum_{i\in C}F_i x_i$。下文 $R$ 的极限包含在先的热力学极限。

## 两枚交点的下界

取非负非零光滑紧支磁窗 $f,g,q$，写
$$
  F=[f]_R,\qquad G'=[g]_R,\qquad Q=[q]_R,\qquad
   [f]_R(i)=\frac{f(i/R)}{R^3\sqrt{g_R}} .
$$
$G$ 仍表示牛顿核。以 $m_R=R^3 b_R$，取[瞬时真交](motion.md#正量的交换)在原律下的两份读数
$$
 \begin{aligned}
    \Gamma^{XY}(a)&=\frac1{m_R}
           \sum_i a(i/R)x_i y_i\,u_{C_i}(F)v_{D_i}(G'),\\
    \Gamma^{XZ}(a)&=\frac1{m_R}
           \sum_j a(j/R)x_j z_j\,u_{C_j}(F)t_{E_j}(Q).
 \end{aligned}
$$
非负非零光滑母窗 $w$ 支在 $Q_1$ 内，$w_{l,p}(a)=l^{-3}w((a-p)/l)$。则对任意固定紧区中的 $p$ 一致有
$$
   \boxed{\qquad
       \liminf_{l\downarrow0}\liminf_R\sqrt l\,
             \mathbb E[\Gamma^{XY}(w_{l,p})\Gamma^{XZ}(w_{l,p})]>0 .
         \qquad}                                                     \tag{1}
$$
可以只留两点 $i,j$ 在 $Rp+sQ_K$ 内由 $X$ 开边接起、且 $u_{C_i}(F)\ge a_0$ 的项，其中 $s=lR$，$K<\infty$ 和 $a_0>0$ 固定。尺度及位置取整不影响结论。证明先在固定小尺度几何中选择三枚同块的 $X$ 标签，再投影三根远端。

## 具有正质量的盒内块

在 $s$ 单位中以 $Rp$ 为原点，写
$$
    \lambda_i=\frac{w((i-Rp)/s)}{m_s},\qquad H=[h]_s ,
$$
其中 $h$ 非负光滑紧支，在 $Q_4$ 上不小于一。$B_i$ 表只用 $Rp+sQ_K$ 内的边得到的 $X$ 块，$K$ 充分大。取非负光滑径向窗 $U_1$ 支在欧氏半径 $3$ 到 $4$ 之间，归一为 $G*U_1$ 在半径 $3$ 以内等于一。设
$$
            U=[U_K]_s,\qquad U_K(a)=K^{-2} U_1(a/K).
$$
其势在 $Q_K$ 上等于一，磁方差极限为 $K\|U_1\|_G^2$。考虑测度
$$
     \mathcal P_K(\Psi)=
           \mathbb E\sum_i\lambda_i x_i y_i
                         u_{C_i}(U)v_{D_i}(U)\Psi_i .
$$
下文小尺度的上下极限先取 $R$ 再取 $l\downarrow0$，记作 $\limsup_*,\liminf_*$。将证明可固定 $K$ 和 $0<d<L<\infty$ 使
$$
       \liminf_*\mathcal P_K\{d\le u_{B_i}(H)\le L\}>0 .            \tag{2}
$$

首先 $\mathcal P_K(1)$ 在每个固定 $K$ 下趋于 $\alpha\int w>0$，由异色张量的 Wick 投影。又由[真交点下界 (1)](joint.md#在一小盒内选交点)，
$$
       \lim_{d\downarrow0}\limsup_{K\to\infty}\limsup_*
                   \mathcal P_K\{u_{C_i}(H)\le2d\}=0 .
$$
这里的大尺度为 $Ks$，小尺度为 $s$，大尺度母窗为 $U_1$，其磁窗乘 $\sqrt K$ 即为 $U$，两者的系数比在格距极限中为一。为说明换尺度，固定 $l,K$ 时 $Ks$ 和 $s$ 的任意固定窗都是原尺度的固定伸缩窗。磁窗、无迹张量及真实普通桥轨迹在这两种单位下均按牛顿缩放取同一参考极限。若沿 $K\to\infty$ 取反例，可对每个 $K$ 先取所需的 $l$，再取格距，使[真交点证明](joint.md)所用的固定窗联合矩、[余图平方误差](spare.md)及轨迹估计均有任意小误差，参照[小盒换单位](mass.md#在小盒内使用一枚远端)。该证明中局部无尘等只涉及小尺度 $s$ 的可数多个固定窗和固定倍率比较，亦可同时对角化。

另一端的上尾只需一次平方。按块符号展开，保留同块项，
$$
   \mathcal P_K(u_{C_i}(U)^2)
        \le \mathbb E\left[
                \Big(\sum_i\lambda_i X_iY_i\Big)X_U^3Y_U\right].
$$
右边极限为 $3\alpha K\|U_1\|_G^2\int w$。同样以 $X_U X_H^2$ 代替 $X_U^3$ 控制 $u_{C_i}(H)^2$ 的积分，右边极限为 $O(1)$，因 $G*U_K$ 在两枚内窗上等于一。因此可另去掉 $u_{C_i}(U)>K^{3/4}$ 和 $u_{C_i}(H)>L$ 的部分，费用至多 $C K^{-1/2}+C/L^2$。

在所剩区域若 $u_{B_i}(H)<d$，则 $u_{C_i\setminus B_i}(H)>d$。相应质量至多
$$
         \frac{K^{3/4}}{d}\,
               \mathbb E\sum_i\lambda_i x_i y_i
                      u_{C_i\setminus B_i}(H)v_{D_i}(U).
$$
期望的上极限为 $O(1/K)$。确实按[开边与路径的共同构造](join.md#给定路径后仍有一份余图开边)，$X$ 路从 $H$ 到 $i$ 必在此前离开 $Q_K$。与 $i$ 到 $U$ 的 $Y$ 路接起后得到普通桥，保留一枚 $w$ 时间标记。按[真实出盒](../saturation/zero.md#牛顿平台)及时间矩取极限，在参考桥首次出盒处用强 Markov 性，至标记的核至多 $C/K$，标记以后的终端势为一，见[同一迂回估计](joint.md#两条参考桥上的费用)。先选 $d$ 小，再选 $K$ 大，使 $C K^{-1/4}/d$ 小，最后选 $L$ 大，得到 (2)。

## 一份局部带号测试

以下固定 (2) 的常数。称局部 $X$ 块 $B$ 合格若 $d\le u_B(H)\le L$，其全图块记为 $C(B)$。取
$$
        S=\sum_{B\ \text{合格}}
              \left(\sum_{i\in B}\lambda_i X_iY_i\right)
              \left(\sum_{j\in B}\lambda_j X_jZ_j\right)
              \left(\sum_{k\in B} H_k X_k\right) .
$$
它只读小盒内的真实自旋及内部开边，三枚 $X$ 标签均在同一局部块。去掉三个标签的所有块限制，得到
$$
             S^0=\left(\sum_i\lambda_i X_iY_i\right)
                  \left(\sum_j\lambda_j X_j Z_j\right)X_H .
$$
展开后平均独立块符号，每一项为零或非负，故 $\mathbb E S^2\le\mathbb E(S^0)^2$ 一致有界。下证
$$
                    \liminf_* \mathbb E[S X_U Y_U Z_U]>0.          \tag{3}
$$

给定 $X$ 的绝对值、开边以及第四至第 $N$ 轴的坐标。$Y,Z$ 的条件律为固定半径的零场平面图。帽号表示这份图的平均。令
$$
  P_B(i)=\lambda_i x_i\mathbf1_{\{i\in B\}},\quad
  A_B=u_{C(B)}(U),\quad
  V_B=\widehat{\mathbb E}Y_{P_B}^2,\quad
  V_U=\widehat{\mathbb E}Y_U^2,\quad
  J_B=\widehat{\mathbb E}[Y_{P_B}Y_U Z_{P_B}Z_U].
$$
平均 $X$ 符号后，(3) 的期望为 $\mathbb E\sum_{B\ \text{合格}}u_B(H) A_B J_B$。而 (2) 的量为 $\mathbb E\sum_{B\ \text{合格}} A_B\widehat{\mathbb E}[Y_{P_B}Y_U]$。由[固定半径的两窗比较 (2)](cluster.md#固定半径的两窗双角比较)及 Hölder，后一量至多
$$
   4^{1/4}
   \left(\mathbb E\sum_B A_B J_B\right)^{1/4}
   \left(\mathbb E\sum_B V_B\right)^{1/4}
   \left(\mathbb E\sum_B A_B^{3/2}\sqrt{V_U}\right)^{1/2},
$$
各和只含合格块。第二份期望至多 $\mathbb E(\sum_i\lambda_i X_iY_i)^2$，因局部同块蕴含全图同块。第三份中合格块数至多 $d^{-2}\sum_C u_C(H)^2$，$A_B$ 至多 $(\sum_C u_C(U)^2)^{1/2}$，这些量及 $V_U$ 由条件 Jensen 和磁高矩控制。故 (2) 与 $u_B(H)\ge d$ 给出 (3)。

## 由球壳移到三根不同的远端

固定 $l$，对 $S$ 使用[内部磁预测](box.md#每色一枚的整组外窗)的三色版。以小尺度坐标看，$l^{-1/2} X_F$ 的极限母窗为 $l^2 f(p+l a)$，其势为 $p_f(p+l a)$，其中 $p_f=G*f$。在 $Q_K$ 上该势与 $p_f(p)(G*U_K)$ 的差可延拓成 Dirichlet 范数 $O_K(l)$ 的全空间势。确实将 $p_f(p+l a)-p_f(p)$ 乘一枚固定的光滑截断，在 $Q_K$ 上等于原差即可。这给两窗在盒上投影之差的同阶估计。另两根腿同理。逐根替换，用 $\|S\|_2=O(1)$ 和三份投影各自有界，得到
$$
   \limsup_R\left|
       l^{-3/2}\mathbb E[S X_FY_{G'} Z_Q]
        -p_f(p)p_g(p)p_q(p)\mathbb E[S X_U Y_U Z_U]\right|\le C_K l .
$$
所有势在中心紧区上有正下界，故由 (3)
$$
                 \liminf_* l^{-3/2}
                         \mathbb E[S X_FY_{G'} Z_Q]>0 .             \tag{4}
$$

## 剔除远端的小块

为上控余项，先把三根远端缩到各自非零的光滑小窗，仍以原字母表示。最终真交和所保留的项都对非负外窗单调，故足够。具体在固定中心 $p$ 附近，令 $f$ 的支撑在与 $p$ 有严格坐标间隙的小盒中。在此间隙选坐标镜面，$g,q$ 的小窗也可取在与镜面严格分离、且与 $p$ 严格分离的各自小盒内，允许分居镜面两侧。对 $p$ 的一个邻域可共用这些窗和镜面，再对紧区有限覆盖。以下 (4) 针对缩小的窗使用。

取支在 $f$ 一侧小盒内部的光滑 $f_0\ge0$，在 $f$ 支撑的邻域上不小于一，且 $f\le f_0$。只在该盒内选取局部 $X$ 块 $A$。为筛去全图块 $u_C(F)\le a$，以下使用两层截断。写 $F_0=[f_0]_R$，令
$$
           W_b=\sum_k F_k X_k\,
                 \mathbf1_{\{u_{A_k}(F_0)\le b\}} .
$$
由[局部无尘 (1)](local.md)，$\lim_{b\downarrow0}\limsup_R\|W_b\|_2=0$；按独立符号展开，所有固定偶次矩不超过原磁窗的对应矩，故任意固定次范数也趋零。

在 (4) 将 $X_F$ 换成 $W_b$，得
$$
             \lim_{b\downarrow0}\limsup_*
                 l^{-3/2}|\mathbb E[S W_bY_{G'} Z_Q]|=0 .          \tag{5}
$$
确实按上述镜面用反射 Cauchy，开边仅在两侧各自盒内使用，给定真实自旋可用独立随机数实现。$W_b$ 一侧的反射范数由普通二阶范数控制，纳入同侧的磁窗后仍由 Hölder 得 $o_b(1)$。$S$ 一侧的反射平方至多将 $S$ 和其镜像都换成 $S^0$ 和相应镜像的读数，因为开边限制只删去独立块符号展开的非负项。这个读数在固定 $l$ 的格距极限后为 $O(l^3)$。事实上由磁窗与张量的联合 Wick 极限，在每个小盒中有三根 $X$、各一根 $Y,Z$，故每个颜色至少一根线接出该小盒。跨到镜像小盒或固定磁窗的线对每个小盒端付 $O(\sqrt l)$，两端都在小盒的内部配对至多一根 $X$ 线，按小尺度牛顿核积分有界。这给两盒合计六个端的费用，证得 (5)。

若 $u_C(F)\le a$，在该块中未被 $W_b$ 收入的 $f$ 质量至多
$$
       a\,\mathbf1_{\{u_C(F_0)>b\}}\le (a/b)\,u_C(F_0).
$$
所以按块符号平均，(4) 中来自 $u_{C(B)}(F)\le a$ 的部分至多
$$
             \mathbb E[S W_b Y_{G'} Z_Q]
                 +(a/b)\mathbb E[S X_{F_0}Y_{G'}Z_Q].
$$
第二项去掉 $a/b$ 后为 $O(l^{3/2})$，同前面的三色预测即可。先选 $b$ 再选 $a=a_0$，由 (4)、(5) 得保留 $u_{C(B)}(F)>a_0$ 后仍有正下界。两层截断容许 $f$ 在支撑边界很小。

最后把 (4) 中三色的块符号全部平均。每对 $i,j$ 已在同一合格 $B$ 内，除 $\lambda_i\lambda_j x_i y_i x_j z_j v_{D_i}(G')t_{E_j}(Q)$ 外的因子为
$$
              u_B(H)u_{C(B)}(F)
                      \le (L/a_0)\,u_{C(B)}(F)^2
$$
于所保留的项。故使用 $\lambda$ 单位的两份真交之积期望至少为 $c l^{3/2}$。每份改回 $w_{l,p}$ 单位要乘 $l^{-3}m_s/m_R\to l^{-1}$。两份相乘即得 (1)。
