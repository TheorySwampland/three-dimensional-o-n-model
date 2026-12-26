# 逐次减去虚拟剂量，在真实首达位置同时检验至五阶

**研究推导，待复核。** 将[常速的五阶耗散](../schur/fifth.md)接到[同一终时的筛选](survivor.md)。新增的三阶能量非负，但整行删去一个位置时可能增加。这里改为每次只减去一小格可用剂量，并在该操作确实降低费用时才扣减。这样可以在同一份给定报告的普通桥上要求低至四阶的加权平方和小，同时五阶的加权平方和大。初始四阶若已大，另留为初图分支。

## 一般的逐次试验

取[任意厚度的初值](startup.md)的三维最近邻、固定 $N\ge3$、偶周期磁化率端点、所选周期极限态、W、宽二荷纪录和多质量分支，$d=o(R),\ td\to\infty,\ t\log R\to0$。用该文 $r=1$ 的带外窗 $U=(U^-+U^+)/2$。可同时用全部 $N$ 个实颜色作输出，向量预测及其费用按分量求和。仍用原带内信号 $q_i=\sqrt2s_i$，设
$$
   C=\operatorname{Cov}_s(q,q),\quad
   m=\mathbb E_s U,\quad U_s=U+b_s q,\quad g=\operatorname{Cov}_s(U_s,q),
       \qquad b_0=\beta,\quad b'=g\Lambda .
$$
$g,b,\beta$ 的输出先写，故 $b$ 是矩阵。$\beta$ 按[起始公式 (1)](startup.md#初始回归)逐输出取转置。真实报告用速率 $\lambda_i$ 在位置取值，$\Lambda$ 为按颜色重复的对角阵。仍令 $B_i(s)$ 为[只读真首达位置的超鞅](reserve.md#结论)。

给每处位置一个初值为 $t$ 的虚拟剂量 $v_i$，它可以在真实读取时等量减少，也可以不报告而单独减少。记 $V$ 为其按颜色重复的对角阵，$w_i$ 为真实累计剂量，故 $v_i+w_i\le t$。给定一个非负函数 $Q(v)$，它还可依赖 $b$ 及当前实场下的后验矩，下文用多项式。要求
$$
                       Q(v)\le\sum_i v_i\partial_i Q(v).
                                                                    \tag{1}
$$
这里 $\partial_i$ 只微分显式的 $v_i$。考虑
$$
                      E=|m|^2+\operatorname{tr}(b C b^\top)+Q(v).
$$
定义 $F_i$ 为在当前状态只读取 $i$ 的全部颜色、令 $v_i'=-1$ 时 $E$ 的瞬时漂移率，包含 $b$ 的变化。

取 $A=td$，$1\le h\le A$，$\theta=\delta h/A$，$\delta>0$ 为充分小固定数。先假定 $Q$ 在初始状态、各 $v_i=t$ 时至多为 $\delta$。把 $t$ 分成 $l$ 格，每格 $\Delta=t/l$。在下列决策之间只使用当前资料。

1. 若实场有一处越一，结束。若存在 $v_i>0$ 且 $\partial_i Q>\theta B_i$，则只将该处 $v_i$ 减少一格，不读任何资料，重新决策。
2. 若存在 $v_i>0$ 且 $F_i<\delta B_i$，则在下一小段时长 $\Delta$ 内读取该处全色，速率一，同时该处 $v_i$ 等量减少，重新决策。
3. 其余情形结束。

每步按预定编号取第一个合格位置。至少有一个剂量在减少，故决策不超过 $l|S|+1$ 次。允许将不报告的步骤也占用长度 $\Delta$ 的时段，只是这段内实场、$b$ 和后验都不变。

### 终时条件

若 $h$ 充分大而 $\delta$ 充分小，在充分大 $R$ 和充分细网格上，有事件概率至少为统一常数 $c>0$，在其上终时 $\tau$ 满足
$$
 \boxed{\begin{gathered}
       \max_i|h_i(\tau)|\le1,\qquad
                     c\le\|\mu_\tau\|\le C_*,\qquad
                  \nu=\mu_\tau/\|\mu_\tau\|,\\
       \int\sum_{k=-d}^d\left(1-\frac{v_{I_k^\gamma}}{t}\right)
                                    d\nu\le C_* d/h,\qquad
           c A\le\sum_i v_i B_i\le C_* A,\\
       Q(v)\le C_* \delta h,\qquad
          F_i\ge \delta B_i,\quad
          \partial_i Q\le\theta B_i\quad(v_i>0).
 \end{gathered}}                                                    \tag{2}
$$
$h_i(\tau)$ 是终时实场，不是参数 $h$。另有
$$
       |m|^2+\operatorname{tr}(b C b^\top)
                  +\sum_i\frac{|b_i-\beta_i|^2}{w_i}\le C_* \delta .
                                                                    \tag{3}
$$
这里 $i$ 指 $N$ 列的一个分块，分母为零时该项为零。未给定报告的成功条件下路径边缘仍受 $C_*\mu_0$ 支配。

事实上逐步漂移给
$$
   \mathbb E E_\tau+
      \theta\mathbb E\sum_{\text{不报告而减量的步}}\Delta B_i
           \le E_{0-}+\delta\mathbb E\int_0^\tau\sum_i\lambda_i B_i\,ds+o(1)
           \le C_*\delta+o(1).
                                                                    \tag{4}
$$
$E_{0-}$ 是任何决策以前的费用，$B_i$ 在求和中取决策时的值。真实剂量项由[标记桥剂量积分](current.md#有限图上的试验)控制。固定 $R$ 时总长度至多 $t|S|$，$b$ 及其导数有确定上界。对下面的 $Q$，它和所需有限阶导数均有与网格无关的确定上界。虚拟减量每段只付 $O_R(\Delta^2)$ 的 Taylor 误差，真实报告每段用左端资料时付 $O_R(\Delta^{3/2})$ 的期望误差，如[剩余剂量估计](reserve.md#支付高二点处的删点)，合计可取任意小。

由反馈恒等式和 (4)，
$$
           \mathbb E\int_0^\tau\sum_i\lambda_i |g_i|^2\,ds
                          \le C_*\delta+o(1).
$$
因而 (3) 由[反馈的时间 Cauchy](startup.md#传到真实终时和最小割)及 Markov 得到。终时桥的质量正底仍由原来两窗的预测小及未接场比较得到，实场越界仍由 $w_i\le t$ 控制。在这份事件上由[首达与占时比较](reserve.md#支付高二点处的删点)，将 $1-v_i/t$ 乘以 $B_i(\tau)$ 再求和即可估计 (2) 的访问损失。对每一步的减量分别用 $B_i$ 的可选取样将期望退回当时资料。真实减量所付期望为 $O(1/t)$，虚拟减量由 (4) 至多为 $C_*\delta/(t\theta)=C_*d/h$。再用 Markov 便给访问损失和 $\sum_i v_i B_i$ 的下界，上界只用 $\sum_i B_i\le(2d+1)\|\mu_\tau\|$。终时的两个逐点不等式由停止规则直接给出，(1) 即给 $Q$ 的上界。实际上由 (4)，在仍有统一正概率的事件上还可加强为
$$
                           Q(v)\le C_* \delta .                    \tag{5}
$$

## 五阶分支

记 $H,J,L$ 为 $U_s$ 和二、三、四份 $q$ 的联合累积量。用波浪线表示把各份 $q$ 换成 $V^{1/2}q$，输出不变。特别 $\widetilde C=V^{1/2} C V^{1/2}$。令
$$
    P=\sum_a \operatorname{tr}(\widetilde C\,\widetilde H_a^2),
    \qquad Q=|\widetilde g|^2+\tfrac12|\widetilde H|^2+
                           \tfrac16\big(|\widetilde J|^2+3P\big),
$$
$a$ 为输出颜色。$Q$ 的三个齐次项非负、次数为一至三，故满足 (1)。$\widetilde H_0=0$，$t|g_0|^2=o(1)$。于是任意充分小的固定 $\delta>0$，充分大 $R$ 时，或者
$$
              t^3|\kappa_0(U+\beta q,q,q,q)|^2\ge3\delta,
                                                                    \tag{6}
$$
或者可以作上述报告，得到 (2)、(3)、(5) 和
$$
   \boxed{\qquad
         |\widetilde g|^2+|\widetilde H|^2+
                |\widetilde J|^2+P\le C_*\delta,\qquad
                    |\widetilde L|^2\ge c\delta td .
            \qquad}                                                 \tag{7}
$$
取 $h=A$ 时，保留剂量的损失比例为 $O(1/A)$。给定 $\delta$ 后，(7) 右边趋于无穷。$v_i=0$ 的位置不计入任何一份累积量范数，仍有绝大部分首达点的 $v_i/t$ 接近一。

确实 $\sum_i v_i F_i$ 是同一状态处令真实报告率为 $v_i$ 且 $v_i'=-v_i$ 时的漂移率。报告率可预测且漂移按位置速率线性相加；这里仅计算瞬时漂移。先冻结 $V$，此时正是对整列 $V^{1/2}q$ 作常速报告并作反馈。由[五阶耗散 (1)](../schur/fifth.md#常速报告)，
$$
 \begin{aligned}
  \mathcal D(|\widetilde J|^2+3P)
        &\le|\widetilde L|^2,\\
  \mathcal D|\widetilde H|^2
        &=|\widetilde J|^2-4P,\qquad
  \mathcal D|\widetilde g|^2=|\widetilde H|^2 .
 \end{aligned}
$$

冻结 $V$ 的这一步只用 $b'=g V$，没有对零精度位置求逆。前两项 $|m|^2+\operatorname{tr}(b C b^\top)$ 的漂移合计 $|\widetilde g|^2$。再对 $Q$ 的各齐次项按 $v_i'=-v_i$ 扣去其次幂倍，得到
$$
        c\delta A\le\delta\sum_i v_i B_i
            \le\sum_i v_i F_i
            \le \tfrac16|\widetilde L|^2-\tfrac72 P .
$$
这与 (5) 即给 (7)。

### 可取的投影与位置

在初值 (6) 中，$U+\beta q$ 的每枚输出只用同色自旋。由分别反号，四个内部指标全部互异时该累积量为零。因此用[共同核 (2)](../schur/killing.md#有限维的共同核)，(6) 的左边可只取输出和第一枚信号内部指标的无迹对称投影，常数改依赖 $N$。对 (7) 的末项，$N=3,4$ 时同样可只取这个投影。$N\ge5$ 时可另付[两列削弱的方向导数 (1)](../schur/repeat.md#只取一份方向)，逐份冻结反馈，原来四枚输入的位置权仍用相同的 $v_i$，增加一枚的位置权只取自被削弱的两列实场。该方向的长度没有统一上界。

在 (7) 的五阶平方中还可删除任一批有序四元组，要求每个位置在其中被使用至多 $\Delta_R$ 次，且对某个 $x'>\max(x,1)$ 有
$$
                     t^3 R^{(1+x')/2}\Delta_R\to0 .
$$
这里 $x$ 为普通盒和的上指数。确实用[任意外腿的稀疏上界 (3)](sparse.md#任意外腿的后验上界)，每项至多另乘 $t^4$，合计只付 $o_{\mathbb P}(td)$；外腿的后验方差紧由 (3) 及原窗二阶矩给出。若 $d=\lfloor R/\log R\rfloor$、$t=(\log R)^2/R$，例如允许所有直径不超过 $R^\gamma$ 的四元组，$\gamma<(5-\max(x,1))/18$。这些结论仍未排除初图 (6)，也未排除大量分离位置上的五阶累积量。
