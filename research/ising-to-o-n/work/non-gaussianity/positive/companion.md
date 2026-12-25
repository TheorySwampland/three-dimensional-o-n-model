# 以递减的保留权同时计算两份三阶校正

**研究推导，待复核。** 对[按整条路径保留后的创新](change.md)，一份校正多项式的附加噪声可由它的条件 Gram 矩阵估计。本页把这张矩阵放入另一份闭合形式的观察方程。方程中筛选本身只产生半正定矩阵的扣除。保留概率与当前中心仍按最后通过全部试验的那份条件律计算。

## 保留过程

使用[整段的真面试验](prune.md#固定在时段末的真面)。把需要的每个试验在段末 $b$ 的通过指示记作 $\zeta_b$，不同试验可以有相同的末时刻。$\zeta_b$ 只用指定真面及后方的自旋、初始资料和至 $b$ 的真实观察。这里的 $\nu$ 是未筛选的实际概率，$\mathcal D$ 包括整个原图，$\mathcal Y_s$ 是至 $s$ 的观察资料，包含初始资料。以下用
$$
       E_s F=E^\nu[F\mid\mathcal Y_s],\qquad
       E_s^G F=E^{\nu^G}[F\mid\mathcal Y_s].
$$
特意将这两个符号分开。给定 $\mathcal D$ 的观察滤过满足[变测度公式](change.md#在原概率与保留概率下观察)的设置。

对每个试验取 $h_{b,s}=E^\nu[\zeta_b\mid\mathcal D,\mathcal Y_s]$。可取连续版本，$s\ge b$ 时等于 $\zeta_b$。定义
$$
     g_s=\mathbf1_{\{\text{对每份试验及每个 }r\le s,\
                              h_{b,r}>1/2\}},\qquad
                 \mathbf1_G=g_M,\quad \pi_s=E_s\mathbf1_G.
$$

有限格盒只需有限份试验。由 Doob，
$$
   \nu(G^c)\le 2\sum_b\nu(\zeta_b=0),\qquad
       \nu\!\left(\inf_s\pi_s\le\tfrac12\right)\le2\nu(G^c).
$$
定义一份未归一为概率的正泛函
$$
             \widetilde E_s F=\frac{E_s[g_s F]}{\pi_s}.
$$
在 $\pi_s\ge1/2$ 时有
$$
 \boxed{\quad
     E_s^G[FF^*]\preccurlyeq\widetilde E_s[FF^*]
                      \preccurlyeq 4 E_s[\zeta_b FF^*].
          \quad}                                                    \tag{1}
$$
这里 $F$ 为任意 $\mathcal D\vee\mathcal Y_s$ 可测向量，右端可选任意一份试验。确实 $\mathbf1_G\le g_s\le2h_{b,s}$。即使在 $g$ 跳至零的时刻，左极限仍有 $g_{s-}\le2h_{b,s}$。对未来资料发生依赖的只有左端的筛选和当前已知的系数，右端的 $\zeta_b$ 可按[固定真面](../slow/junction.md#真面与筛选表)处理。这允许同一条曲线上所有时刻都使用那个时段末的试验。特别，[该页的四阶 Schatten 界 (3)](../slow/junction.md#终止处的条件结论)的证明直接适用于 $\widetilde E_s$，只须在范数开根后多付因子二，并对这里的 $G$ 计算中心。

## 正泛函的微分

采用[条件律下的创新 (1)、(2)](change.md#在原概率与保留概率下观察)，在 $\nu^G$ 下计算。记
$$
       m=E_s^G Q,\quad \bar v=E_s^G v,\quad
       \chi=v-\bar v,\qquad
       dW=dY-(\sqrt\lambda m+\bar v)\,ds.
$$
对任何固定有界的原图标量 $F$，
$$
       d\widetilde E_s F
            =\widetilde E_{s-}\!\left[
                    F\big(\sqrt\lambda(Q-m)-\bar v\big)\right]\cdot dW
                       -d\Lambda_s(F),                             \tag{2}
$$
其中 $\Lambda$ 的增量是正泛函。

为验证 (2)，先切到给定初始资料后 $\mathcal D$ 与整条观察独立，且观察为标准布朗运动的参考概率。令 $L_s(D)$ 是给定原图 $D$ 的观察似然，$\mu_0$ 为只给初始资料时原概率 $\nu$ 下 $D$ 的律。于是
$$
   d L_s=L_s(\sqrt\lambda Q)\cdot dY,\qquad
     L_s^G=\int L_s(D)\Pr_\nu(G\mid D,\mathcal Y_s)\,d\mu_0(D).
$$
$L_s^G$ 是通过事件与观察的联合密度，$dL_s^G=L_s^G(\sqrt\lambda m+\bar v)\cdot dY$。这一式也可由给定 $D$ 的通过概率鞅与 $L_s$ 相乘再积分得到。

分子 $\int F(D)L_s(D)g_s(D)\,d\mu_0(D)$ 的微分由似然项和 $dg$ 项组成。与 $L_s^G$ 相除，鞅以 $W$ 表示时正好消去比值的二次漂移，且
$$
        d\Lambda_s(F)=\frac{\int
                   F(D)L_s(D)\,(-dg_s(D))\,d\mu_0(D)}{L_s^G} .
$$
这是 $s>0$ 时的表达式，初始已被去掉的质量算入零时值。$g_s$ 非增，故对同一次有限多项式计算，$d\Lambda_s(FF^*)\succeq0$，也可用当前连续可测系数。以上可先对似然、逆分母和二次变差局部化，再按有界原图读数作随机 Fubini。每张有限格盒中信号、速率有界，原图条件下似然上确界有有限二阶矩，且 $g$ 的总变差至多一，故分子两项均有上述表示。在 $\nu^G$ 下所用分母在整段上保持正。

## 两侧各一份校正

令 $T_s(z)$ 为 $\log E_s^G e^{z\cdot Q}$ 截至三阶的 Taylor 多项式，取
$$
 \begin{aligned}
       \mathcal W_s(z)&=e^{z\cdot Q-T_s(z)},\qquad
                W_b=\nabla^b\mathcal W_s(0),\\
       \Gamma_s(z,w)&=\widetilde E_s[\mathcal W_s(z)\mathcal W_s(w)],\\
       R_b(z)&=\frac{1}{b!}
            \big(\sqrt\lambda K_{b+1}^G+E_s^G[\chi W_b]\big):z^{\otimes b},
                  \qquad R=R_1+R_2+R_3 .
 \end{aligned}
$$

下标 $b$ 表齐次多项式。$K_{b+1}^G$ 取 $\nu^G$ 的后验累积量，首个位置保留为噪声行，$\sqrt\lambda$ 按该行乘。全文在形式级数中计算，$U^2$ 对向量多项式表示 $U\cdot U$。令
$$
 \begin{aligned}
    H_i(z,w)&=\widetilde E_s\big[
              (\sqrt{\lambda_i}(Q_i-m_i)-\bar v_i)
                         \mathcal W_s(z)\mathcal W_s(w)\big]
                    -(R_i(z)+R_i(w))\Gamma_s(z,w),\\
    H^{[z]}&=H+R_3(z)\Gamma,\qquad
                   H^{[w]}=H+R_3(w)\Gamma.
 \end{aligned}
$$
在第一行中 $R_i$ 指向量 $R$ 的第 $i$ 个分量；第二行 $R_3$ 仍指三次齐次部分。噪声系数在积分中均用左极限。则
$$
  \boxed{\begin{aligned}
     d\Gamma={}&H\cdot dW-dD\\
        &-\Big(R(z)\cdot H^{[z]}
                +\tfrac12\big(R_2(z)^2-R_3(z)^2\big)\Gamma\Big)ds\\
        &-\Big(R(w)\cdot H^{[w]}
                +\tfrac12\big(R_2(w)^2-R_3(w)^2\big)\Gamma\Big)ds,\\
     dD={}&d\Lambda_s(\mathcal W_s(z)\mathcal W_s(w))
                           +R(z)\cdot R(w)\,\Gamma\,ds .
       \end{aligned}}                                              \tag{3}
$$

确实由[对数矩母函数的微分](change.md#三阶校正)，
$$
        dT_s(z)=R(z)\cdot dW-\tfrac12[R(z)^2]_{\le3}ds.
$$
对 $\widetilde E_s e^{(z+w)\cdot Q}$ 使用 (2)，再乘 $e^{-T_s(z)-T_s(w)}$。漂移除去纯筛选项后为
$$
     -(R(z)+R(w))\cdot H
             -\tfrac12\big([R(z)^2]_{>3}+[R(w)^2]_{>3}\big)\Gamma
             -R(z)\cdot R(w)\Gamma .
$$
因 $\tfrac12[R^2]_{>3}=R\cdot R_3+\tfrac12(R_2^2-R_3^2)$，即得 (3)。两变量有相同的展开约定，矩阵元取各自的导数，不把阶乘放入 $W_b$。

$D$ 的两项都是半正定增量。第二项沿噪声行求和，每一行都是用同一个多项式乘两侧的 $\mathcal W_s$ 再取 $\widetilde E_s$。所以可以合在[累计扣除的估计 (2)](dominance.md#记号及估计)里。若某一行矩形估计须对纯筛选单独核算，也可以将 $R(z)\cdot R(w)\Gamma$ 并入普通漂移。

噪声另有仅用 $\Gamma$ 本身的表示，记 $D_b(z)=E_s^G[\chi W_b]:z^{\otimes b}/b!$，则
$$
   \boxed{\qquad
      H^{[z]}=\sqrt\lambda\,\nabla_z\Gamma
                -(\bar v+D_1(z)+D_2(z)+R(w))\Gamma .
          \qquad}                                                  \tag{4}
$$
交换 $z,w$ 也成立。确实将 $Q_i$ 对 $\mathcal W(z)$ 的乘法换成 $\partial_{z_i}+\partial_{z_i}T$，来自二、三阶累积量的两个热噪声项与 $R_1(z),R_2(z)$ 中的相应部分抵消。这样 $H$ 与 $H^{[z]}$ 的首项均为向上一级的一份导数。添入同侧的其余因子只有 $\bar v$、$D_1,D_2,R_3$，只须 Hilbert–Schmidt 范数。另一侧另有 $R_1,R_2$，可用[另一侧添槽 (2)](creation.md#观察行在添入张量的另一侧)。

## 逐元停止

沿用[随机终点](phase.md#每一份表自己的终点)及[形状权](ladder.md#权和阶数)，令 $v_0>0$ 为辅助半径。将 $\Gamma_{j,k}$ 行表乘
$$
            d_j(\mathbf x)=
                   \frac{\sqrt{\rho_j(\mathbf x)}}{\sqrt{j!}\,v_0^j},
                   \qquad 0\le j\le J ,
$$
列作相同处理。空表权为一。行和列各带一份终点 $r,r'$，故共同空间为
$\mathcal V=\bigoplus_{j,\mathbf x} L^2(\nu_{\mathbf x})$。于是任一时刻的这张加权矩阵仍半正定。

把 (3) 的所有微分在两侧各乘 $P_s=\mathbf1_{\{r\ge s\}}$，积分到 $t\wedge\tau$ 后称为冻结矩阵 $A_t$。其中 $\tau$ 为公共停时。于是 $P_t A_t P_t$ 正是当前矩阵在尚未结束的终点上的压缩，特别在 $t\le\tau$ 时仍半正定。对第 $j$ 阶行、列同时限制第一槽在 $I$，在这份压缩上沿 $r,r'$ 取常数方向，归一化后的 Gram 矩阵带因子 $\sqrt{w_{\mathbf x}(t)}d_j(\mathbf x)$。因此由 (1)，
$$
    \|\Gamma_{j,I}^G(1)\|_{\rm op}^{1/2}
             \le\sqrt{j!}\,v_0^j
                  \|P_t A_{t;I,I}P_t\|_{S_4}^{1/2}.                \tag{5}
$$
左侧使用[附加噪声 (5)](change.md#新噪声所需的界)的记号。准确地说，取常数方向时在每个 $L^2(\nu_{\mathbf x})$ 上使用 $\mathbf1_{\{r\ge t\}}/\sqrt{w_{\mathbf x}(t)}$，零分母的坐标略去。

例如若 $v_0\le u/2$ 且
$\sup_{t\le\tau}\|P_t A_{t;I,I}P_t\|_{S_4}^{1/2}\le C n^C w(I)^\delta$，则[附加噪声 (7)](change.md#一份量级检验)成立。无需在 $j$ 上再用 Stirling，直接求和 $(v_0/u)^j$ 即可。同样的推论允许在左侧先取外部 $L^p$，只要已对 $\int E_s^G|v|^2ds$ 使用确定的停止上界。
