# 真半空间与一张格点面的报告也有真实边缘二阶密度

**原格定理，研究推导待复核。** 沿用[真半空间与面、体报告](mirror.md)的两种尺度前提，特别可取无全格距假设的[正下密度纪录](prefix.md)。此前真实边缘下的二阶密度用到 $d=3$ 才有的二次迹上界。本页去掉此限制。匹配协方差选在辅助正场上，再以零场的割边导数保留三次迹。

## 结论

记 $\mathcal Y_t=\sqrt t S+Z$，$S_i=\sqrt{f_i}s_i/a_R$。$V$ 是相距至少 $cR$ 的整个真过去，$P_t$ 为报告律，$D_t$ 为 $(V,\mathcal Y_t)$ 相对于真实边缘乘积的密度。对 $d=2,3$ 都有
$$
       \boxed{\quad
          E_{\rm prod}D_t^2,\quad E_{\rm prod}D_t^{-u}
                    \ \le\ \exp(C_u L(t))
                       \quad (u>0,\quad L(t)=t+t^{1/\delta}) .
       \quad}                                                       \tag{1}
$$
两端任意独立观测通道以后仍成立。尤其给定一张与 $V$ 相隔 $cR$ 的格点面内边长 $R$ 的方窗，每点两色都加独立标准高斯噪声，读数精度为 $t/(R^2 a_R^2)$，有上述界。

令 $C_t:L^2(P_t)\to L^2(V)$ 是条件期望，$G_t=C_t^* C_t$ 即给定报告预测其镜像报告的算子。还是两种维数均有
$$
        \operatorname{Tr}G_t\le e^{C L(t)},\qquad
                    \lambda_2(G_t)\le1-c e^{-C L(t)} .             \tag{2}
$$
$\lambda_2$ 是常数正交补上的算子范数。这里没有从固定精度得到精确单层的转移热迹。

## 匹配高斯的平方积分

只须证明对每个 $t\ge0$ 存在一张确定的实对称矩阵 $0\preceq S_0\preceq I$，使
$$
   E_V\int
    \left(\frac{dP(\mathcal Y_t\in dy\mid V)}{dQ(dy)}\right)^2
                      dQ(y)\le e^{C L(t)},
       \qquad Q=\mathcal N(0,I+S_0\otimes I_2).                    \tag{3}
$$
事实上固定 $M>1$，在精度 $Mt$ 取 (3) 的参考。到精度 $t$ 的高斯通道把它送到
$Q_0=\mathcal N(0,I+M^{-1}S_0\otimes I_2)$。两端分别白化后，相关算子范数至多 $\sqrt{2/M}$。故对任意固定 $q\ge2,u>0$，先取 $M$ 充分大，以 $F_0$ 记条件报告对 $Q_0$ 的密度，就有
$$
    E_V\|F_0\|_{L^q(Q_0)}^2\le e^{C_q L(t)},\qquad
    E_V\int F_0^{-u}dQ_0\le e^{C_u L(t)}.
$$
这里常数可依赖同时选定的 $q,u$。先沿相关系数 $\sqrt{2/M}$ 的半群用[超收缩与反超收缩](mirror.md#体积的条件密度)，余下收缩用条件 Jensen。取 $q,u$ 足够大，照同处的真实边缘比较及[条件期望的谱隙](gram.md#迹和常数向量外的谱隙)即得 (1)、(2)。下文只做 (3)。

令 $U=\sqrt t S$，$U'$ 取镜像点的相同读数。写 $\lambda_i=t f_i/a_R^2$。使用[反射后的一组镜像边](mirror.md#条件抽样只加一组镜像边)及对称辅助纵场 $H$。将该文的场常数 $L_0$ 再增大，使
$$
 C_0=\begin{pmatrix}A&Q_1\\ Q_1&A\end{pmatrix}
      =\sqrt{\widetilde\Lambda}K_H\sqrt{\widetilde\Lambda},\qquad
 \|C_0\|\le1/100,\qquad N+\operatorname{Tr} A^4+
                             \operatorname{Tr}Q_1\le C L(t).        \tag{4}
$$
$\widetilde\Lambda$ 在两侧都取相同的 $\lambda$，$Q_1\succeq0$ 为初始交叉块，$N=\sum_i\lambda_i m_i(H)^2$ 求一侧。选
$$
                        S_0=A(I-2A)^{-1}.
$$
记 $A$ 在两色上同样作用。对高斯均值 $U,U'$ 的两份密度相乘，除以 $Q$ 的密度作积分。再用整层 Markov 性把条件两份换为镜像，得到 (3) 左边恰为
$$
       \frac{\det(I-A)^2}{\det(I-2A)}
       E_0\exp\!\left(U\cdot U'-D\right),\qquad
            D=\tfrac12 (U+U')^{\mathsf T} A(U+U').                 \tag{5}
$$
确实高斯配方中的衰减矩阵是 $S_0(I+2S_0)^{-1}=A$。每个颜色支付 $\det(I+S_0)/\sqrt{\det(I+2S_0)}$，即得前因子。$E_0$ 是原图零场，未加 $H$。

以下加边和矩阵估计均可先在镜像对称的有限自由盒上进行，再取自由穷竭。固定观测时涉及的支撑及矩阵有限，所有增边都是有限读数的有界倾斜。$H$ 中各磁场响应与横向核也可取同一穷竭极限。

## 三次迹的系数

以 $E_x$ 表在原零场图上加镜像边 $x\lambda_i$ 后的平均，$0\le x\le1$。记其单分量核在两侧都以 $\sqrt{\lambda_i}$ 加权后的矩阵为
$$
                \begin{pmatrix}B_x&F_x\\ F_x&B_x\end{pmatrix}.
$$
两块均逐项非负。另以 $\widetilde C_x$ 记同样加权、再施加纵场 $H$ 的横向矩阵，$\widetilde b_x$ 记相应加权纵向均值。由[整组镜像边的估计](mirror.md#一次交叉读数)，令 $P$ 交换两块，
$$
 \begin{aligned}
    \|\widetilde b_x\|^2&\le 8 N,\qquad
    0\le\widetilde C_x\le (I-x C_0P)^{-1}C_0
                                             \quad\text{逐项},\\
    \|\widetilde C_x\|&\le1/50,\qquad
    \operatorname{Tr}(\widetilde C_x^4)\le C L(t).
 \end{aligned}                                                     \tag{6}
$$
第二行先用逐项非负控制范数和四步迹，再用预解式及
$\operatorname{Tr}C_0^4\le C(\operatorname{Tr}A^4+\operatorname{Tr}Q_1^4)$。撤场后的核逐项至多为 $\widetilde C_x+\widetilde b_x\widetilde b_x^{\mathsf T}/2$，故
$$
                         \operatorname{Tr} A^2 F_x\le C L(t).       \tag{7}
$$
具体地，均值项付 $C\|A\|^2 N$，对预解式的交叉块先把 $C_0$ 改为 $\operatorname{diag}(A,A)$，由该文的迹范数估计只付 $C\|A\|^2\operatorname{Tr}Q_1$。改后交叉块为 $x A^2(I-x^2 A^2)^{-1}$，与 $A^2$ 配对后只付四次迹。

另一方面，[零场割边单边导数 (1)](glue.md#单边导数)在单色单位下给
$$
 \frac{d}{dx}F_x(i,j)\ge
    \sum_k\left(
       \sqrt{B_x(i,k)B_x(k,j)}
             -\sqrt{F_x(i,k)F_x(k,j)}
           \right)^2 .
$$
$B_x\ge A$ 逐项由零场增边及撤场给出。对右边先取 $B_x$ 换成 $A$ 以后的差的正部平方。由
$2\sqrt{a b c d}\le a d+b c$，得
$$
              \frac{d}{dx}F_x \ge A^2-A F_x-F_x A
                                            \quad\text{逐项}.
$$
以 $A$ 配对并用 (7) 积分得 $\operatorname{Tr}A F_1\ge\operatorname{Tr}A^3-C L(t)$。于是
$$
 \boxed{\quad
        E_1 D=2\operatorname{Tr}A(B_1+F_1)
            \ge 2\operatorname{Tr}A^2+2\operatorname{Tr}A^3-C L(t).
         \quad}                                                     \tag{8}
$$
这一步利用每条新增边的非负导数，只在一次交叉项上支付均值。若直接估计 $\operatorname{Tr}AF_x^2$，均值项可能损失 $N^2$。

## 中心化负二次型

在 $E_1$ 下用[中心化二次型 (1)](quadratic.md)于 $D$，加权自旋为 $U,U'$，所用空间矩阵为
$$
                  A_*=\tfrac12\begin{pmatrix}A&A\\ A&A\end{pmatrix}.
$$
它逐项非负且半正定。右侧辅助场仍取 $H$，由 (6) 有
$\|\widetilde C_1^{1/2}A_* \widetilde C_1^{1/2}\|\le1/32$，故
$$
     \log E_1 e^{-D+E_1D}
         \le C\left(N+
                 \operatorname{Tr}(A_* \widetilde C_1 A_*\widetilde C_1)
                    \right)\le C'L(t).                             \tag{9}
$$
末步由 Schatten 范数的 Hölder 和 (6)。左边是加边后的**零场**中心化矩，辅助正场只在右端。

在 (5) 取对数。由 (4)，前因子为
$\operatorname{Tr}A^2+2\operatorname{Tr}A^3+O(\operatorname{Tr}A^4)$。再由[镜像增压 (5)](mirror.md#一次交叉读数)有 $\log E_0 e^{U\cdot U'}\le\operatorname{Tr}A^2+C L(t)$。余下为 $\log E_1 e^{-D}$，代入 (8)、(9)，二次和三次迹都消去，即证 (3)。在面窗中只要求四次迹可控，既没有假定三次迹一致有界，也不需要把真角条件律换为高斯。
