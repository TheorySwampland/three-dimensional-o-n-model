# 把胞内检验代回外层，得到平方泡图的 $26/21$ 次对数幂

**研究推导，待复核。** 模型、$G,g_s,X_s,A_s,D_s,\mathcal B_s$ 和 W 同[第一次对数幂下界](power.md)。在 W 下，
$$
             \boxed{\qquad
           \mathcal B_r\gtrsim
                 \frac{(\log r)^{26/21}}{(\log\log r)^2}
                       \qquad (r\text{ 充分大}).
             \qquad}                                                \tag{1}
$$
特别地，若所有充分大半径都有 $D_r\lesssim(\log r)^p$，$p<5/21$，则 W 不成立。下文将[下一次失败](second.md)的用法限于一个浅区，在其余深区把[平移辅助镜面的胞内估计](cell.md)代入[删圈](erase.md)。这仍未涉及对全部半径的 $\mathcal B_r\lesssim D_r$。

## 参数

取 $L$ 充分大，$b=\lceil\log_2 L\rceil$，$P=1+\mathcal B_{2^L}/L$，令
$$
                       T=\max(P b,L^{9/40}).
$$
只须考虑 $T\le L^{5/21}$。使用[局部振幅选块 (4)](power.md#尺度和局部振幅)，对任意 $\sqrt L\le J\le L/2$ 取 $I_J$，大小至少为 $cJ/b$。下文还在更小的段使用同一选法。实际上该证明只要求 $J/b\to\infty$，因该页 (2) 的上下界用于最早至零的全部二进指标，故对 $J\ge L^{1/4}$ 同样成立。令
$$
                         E_J=T L/J .
$$
这只放大了允许的振幅平方。取宏观 $R=2^{i_0}$，$i_0\in I_{\lfloor L/3\rfloor}$。仍用两端正源 $w_+,w_-$ 及 $w=w_++w_-$。$K$ 为充分大的固定常数，外层孔集 $S$ 均取在 $Q_{KR}$。

## 选中胞上的估计

按[深部容量的分段](power.md#一份真空的深部容量)取 $J=\lceil\sqrt L\rceil,8192\lceil\sqrt L\rceil,\ldots$，到 $2J\le L/2048$。对每个 $i\in I_J$ 取 $s=8\cdot2^i$、$j=i+3$。在任意有限原图 $0\le J_{xy}\le\beta_\chi$ 及额外的半径 $p$ 下，记 $F=F^p$，$q_x=p_x^2$，$m=Fw$。给定非负向量 $\mu$，令
$$
 \begin{gathered}
      \nu_x=\mu_x m_x/\sqrt{A_R},\qquad
      \sigma(B)=\sum_{x\in B} q_x\mu_x,\\
      Q(B)^2=\frac1{s^3 A_s^2}
          \sum_{y\in B+Q_s}
             \left(\sum_{x\in B}\mu_x F_{xy}\right)^2 .
 \end{gathered}
$$
其中 $B$ 是与 $Q_{KR}$ 相交的边长 $s/64$ 的格胞。将[胞内不等式 (2)](cell.md)局部化后，有
$$
       \nu(B)^2\lesssim_K
               b^4\frac{E_J^4 D_s}{j}\,
                        \sigma(B)Q(B)+L^{-100}\sigma(B)^2.          \tag{2}
$$

逐项说明局部化。所引文用的宏观指数改为 $i_0\asymp L$，$s$ 仍在其允许范围内。其条件 $D_{2^u}\le P$ 在此只需作如下修改。

* 由 $i\in I_J$，在 $t\le 4s$ 上有 $g_t\lesssim\sqrt{E_J}(1+t)^{-3/2}(s/(1+t))^{1/b}$，且 $c/E_J\lesssim D_s\lesssim E_J$，见[原振幅与折叠界](power.md#只查选中的行和)。故所引文浅部 (3) 和平均点数 (4) 中可用 $E_J$ 代替 $P$。因 $\delta\ge L^{-D_0}$，求和多出的 $\delta^{-1/b}$ 有固定上界。更小位置在浅层求和中直接以指数 $1/2+1/b$ 计算。该文其余只需 $L$ 固定幂的粗估计仍成立，因全部 $D_{2^u}\lesssim LP$ 于 $u\le L$，且 $X_R\gtrsim R$。
* 在局部辅助面的每个更小指标段 $[v,2v)$（左端从 $\lceil\sqrt j\rceil$ 起，沿同一倍率到 $2v\le j/2048$）取 $I_v$ 中满足振幅条件的至少 $cv/b$ 个下降纪录。对应权为 $1/(X_{2^u} E_v^3)$，$u\in I_v$，由[移动面振幅](row.md)和 $E_v^{1/b}\lesssim1$ 保证全部行和系数。每段的容量门槛取 $c v/(b E_v^3)$。由于 $E_v\asymp E_J(j/v)$，它是末段门槛的常数倍乘 $(v/j)^4$。按[逐段费用 (8)](power.md#一份真空的深部容量)同一几何和，辅助面容量期望上界为 $C n_s E_J^3 b/j$，$n_s$ 中用 $E_J$。误差幂次可固定充分大，因 $j\ge\sqrt L$。其余的空间平均只要求平均胞上界与平移独立性。
* [胞内检验](cell.md)对总量为一的 $\mu$ 取 $q=Q(B)+L^{-D_1}$，此处的 $q$ 是该页的辅助正数。$\sum_{y\in B+Q_s}h_y^2\lesssim \mathcal B_{2^L}$ 由 Jensen 成立，故它仍不超过 $L$ 的固定幂。终端 $w$ 的逐点权仍至多 $1/\sqrt{R^3 X_R}$。薄层内的例外仍可取任意固定负幂。最后按该页的带腿核处理，得到 (2)。

## 删除时按原始归一的响应分档

在[分档删圈 (2)–(4)](erase.md#一个激活点)中改用
$$
     \widetilde M(p)=\sum_{x\in S:q_x>0} m_x^2/q_x,\qquad
                 \mu_x=\mathbf1_S(x)m_x/q_x ,
$$
其中 $q_x=0$ 取 $\mu_x=0$。设 $N=A_R|S|$，则在每一步有 $\mu_x\lesssim_K\sqrt{A_R}$，$\widetilde M\lesssim_K N$。固定 $M_*>0$，若对每个分档终态有
$$
      \widetilde M>M_*
       \quad\Longrightarrow\quad
       \widetilde M^2\le\epsilon\,\mu^{\mathsf T}F\mu ,
                                                                    \tag{3}
$$
那么原图普通桥命中 $S$ 的质量至多
$$
               C_K\epsilon(1+\log_+(N/\epsilon))+M_* .              \tag{4}
$$
确实一档开始时选第二源为当时的 $\mu$，档内不变，仍按[固定第二源](erase.md#一档内保持第二个源)的最大违例规则选激活点。终态的 $\mu$ 逐点至多是初态第二源的固定倍数，在初态图上以新旧半径之比应用[逐点上界](erase.md#收尾)即可。故若本档比值门槛为 $t$，终态有 $\mu^{\mathsf T}F\mu\le C t\widetilde M$。未到 $M_*$ 时得到 $\widetilde M\le C t\epsilon$。一档的期望费用仍至多 $2\widetilde M_{\rm in}/t$。从 $t=\max(1,N/\epsilon)$ 开始逐次减半，首次 $t\le1$ 或 $\widetilde M\le M_*$ 即收尾。终态的硬命中由 $\widetilde M$ 本身控制。这证明 (4)。

## 第二个深部核

对前述外层指标段定义
$$
              k_1=1,\qquad
              k_s=\frac{(j/L)^{11}}{X_{2^i}}\quad
                      (i\in I_J,\ s=8\cdot 2^i,\ j=i+3),
       \qquad \mathcal K_{xy}=\sum_s k_s\mathbf1_{\{|x-y|\le s\}} .
$$
令 $M_*=b^{-1/4}$，预设 $N\le N_*=b^{9/2} T^6/L$，取 $\tau^2=1/(4b^{1/4} N_*)$。在任一 $\widetilde M>M_*$ 的状态，只保留 $m_x/q_x\ge\tau\sqrt{A_R}$ 的点，限制后的 $\mu$ 记为 $\mu'$，对应的 $\nu$ 记为 $\nu'$。被略去的 $\widetilde M$ 至多 $N\tau^2\le M_*/4$，故
$$
          \nu'(S)\ge \widetilde M/(2\sqrt{A_R}),\qquad
          \sigma'(B)\le \nu'(B)/\tau .
$$
将 (2) 用于 $\mu'$。因 $\tau^{-2}\le L^5$，可吸收最后一项，得到
$$
        \nu'(B)^2\lesssim_K b^8
            \frac{E_J^8 D_s^2}{j^2\tau^2}\, Q'(B)^2.
$$
乘以 $k_s$。用 $X_s\asymp X_{2^i}$、$D_s\lesssim E_J$、$E_J\asymp TL/j$，有
$$
       k_s\frac{E_J^8 D_s^2}{j^2}
            \lesssim \frac{T^9}{L^2} A_s .
$$
这里恰用了 $(j/L)^{11}$，因为 $A_s=D_s/X_s$。又 $A_s Q'(B)^2$ 等于 $1/X_s$ 乘相应格胞的行平方和。不同胞的起点不交，求和可把它们合起来，末点在 $B+Q_s$ 时距这些起点至多 $2s$。对每个所选 $s$ 有 $1-X_{2s}/X_{4s}\gtrsim1$，与[式 (3)](power.md#尺度和局部振幅)同证。故可用[壳二次和 (4)](shell.md#所有壳的二次和)在 $2s$ 上求和。

令 $H=(\mu')^{\mathsf T} F\mu'$。假定 $Z=A_R\sum_{x,y\in S} A_{1\vee|x-y|}\le L^{c_2}$，$c_2$ 固定，则壳二次和的 $H_*\lesssim_K Z$。而仅对角就有 $H\ge\sum_x q_x(\mu'_x)^2\ge \widetilde M/2$。所以对数损失至多 $C b^2$。同一层所有距离 $\le s$ 的 $\nu'$ 对的总权至多为 $C\sum_B\nu'(B)^2$，因每胞只有固定数目邻胞。$s=1$ 项用 $m_x\lesssim q_x\sqrt{A_R}$ 给 $C H$，又 $T^9/L^2\ge1$。因此
$$
    \frac{\widetilde M^2}{4 A_R C_{\mathcal K}(S)}
       \le (\nu')^{\mathsf T}\mathcal K\nu'
       \lesssim_{K,c_2} b^{10}\frac{T^9}{L^2\tau^2} H .
$$
$H\le\mu^{\mathsf T} F\mu$，故 (3) 可取
$$
          \epsilon=C_{K,c_2}\, b^{41/4}\frac{T^9 N_*}{L^2}
                            A_R C_{\mathcal K}(S)+L^{-1}.
                                                                    \tag{5}
$$

## 在两种深度上分别使用

用[六份首次失败](second.md#六份按先后次序停止)的试验。最浅层至 $\delta_0 R$，$\delta_0=c_0/T^2$，仍用普通浅层差分，先固定大 $K$ 再固定小 $c_0$。置
$$
                       \delta_1=\frac{L^2}{b^{17/2}T^{10}} .
$$
由 $L^{9/40}\le T\le L^{5/21}$，有 $\delta_0\le\delta_1<1/128$ 于充分大的 $L$。对于 $\delta_0 R\le d<\delta_1 R$ 的各个二进倍率层，仍使用原来的 $\mathcal J$ 和[第二次失败的上界](second.md#独立均衡测度的应用)，其中 $E$ 换为增大的 $T$，$P^3 b^4$ 换为 $T^3 b$。保留前因子 $dT/R$，按层求和后总费用至多
$$
                  C_K\frac{T^5 b^4}{L}\sqrt{\delta_1}+o(1)
                        =O_K(b^{-1/4})+o(1).
$$
跨越 $\delta_1 R$ 的末层可截短，或重计一次。取盒上极限时所有位置和参数先固定。

对更深区域，每一份只取 $S=F_{\rm fold}\cap Q_{KR}\cap\{x_1\ge\delta_1 R\}$。以 $\overline{\mathbb E}$ 表折叠盒穷竭的期望上极限。[原始触面计数与均衡测度](power.md#一份真空的深部容量)给
$$
      \overline{\mathbb E} N\lesssim_K T/\sqrt{\delta_1}
                                =N_*/b^{1/4},\qquad
      A_R\overline{\mathbb E} C_{\mathcal K}(S)
                            \lesssim_K b^{3/4} N_*/L .
$$
第二式只需把原门槛改为 $c (J/b)(J/L)^{11}$，因为每个成功指标提供 $c(J/L)^{11}$，每段指标数至少 $c J/b$。相邻段倍率 $8192$ 的费用指数从 $4$ 提高到 $12$，原来的 $D=40$ 及相应试验次数仍足够。$Z$ 有固定幂期望界，见[双访估计](power.md#将容量用于普通桥)。故除去 $o(1)$ 概率的例外，$N\le N_*$ 且 $Z\le L^{c_2}$，其中 $c_2$ 取充分大。例外只用原始桥总质量上界。

在其余样本按 (4)–(5) 付硬命中费用，因为最早的失败点一定在相应触面集中。取折叠期望，对数损失至多 $C b$，总贡献至多
$$
                C_K b^{12}\frac{T^9 N_*^2}{L^3}+o(1)
                    = C_K\frac{b^{21}T^{21}}{L^5}+o(1).
$$
原始混合桥总质量有正下界，远面及最浅层的合计费用可小于其一半。因此 $b^{21}T^{21}\gtrsim L^5$。因 $(9/40)\cdot21<5$，$T=P b$，从而 $P^{21} b^{42}\gtrsim L^5$，由泡图单调性即得 (1)。
