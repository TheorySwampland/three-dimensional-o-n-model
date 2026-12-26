# 同一时刻用预定磁窗检验穿带流和割内三阶

**研究推导，待复核。** 在[穿带流](flow.md)中每一段都按当时协方差平方最便宜的割读资料。该割的费用也给出当前最小费用的上切函数。在它的漂移中，协方差矩阵产生的项自动非正，正项只用割内的三阶累积量。由此可以在**同一时刻、同一报告**要求一份穿带流和一份按该流选出的三阶检验，不用扣去随机回归。另用一次有限维极小极大使流的未给定报告边缘受原始普通桥支配。

## 试验和结论

取三维零场最近邻单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取其周期极限态。假定 W，沿[带外窗](outside.md)的 $3/2<\rho<2$ 宽纪录及多质量共同子列。若磁谱有至少 $r+1$ 个支撑点，取该文的预定窗 $U=(U^-+U^+)/2$，及
$$
 \begin{gathered}
      1/(4r)<\eta<1,\qquad d=\lfloor R^{1-\eta}\rfloor,\qquad
         t\log R\longrightarrow0,\qquad td\longrightarrow\infty,
              \qquad (td) R^{1-4r\eta}\longrightarrow0,\\
      S=Q_{\lfloor MR\rfloor}\cap\{|i_1|\le d\},\qquad
      q_i=\sqrt2 s_i,\quad q=(q_i)_{i\in S}.
 \end{gathered}
$$
$M$ 是固定充分大的常数。用[自适应报告](pass.md#自适应报告的分隔作用)的 $dY_i=\sqrt{\lambda_i}\,q_i\,ds+dB_i$，$0\le s\le t$，同点全色同时报告，速率在 $[0,1]$ 内。给定报告至 $s$，置
$$
   g_i(s)=\operatorname{Cov}_s(q_i,U),\qquad
   c_i(s)=|g_i(s)|^2,\qquad H_{ij}(s)=\kappa_s(U,q_i,q_j).
$$
三阶的平方范数计 $N^2$ 对颜色。由[带外窗 (3)、(5)](outside.md#消掉法向导数)，
$$
      t\sum_i c_i(0)=o(1),\qquad
      \liminf_R\mathbb E U^- U^+>0,\qquad
                  \sup_R\mathbb E[|U^-|^4+|U^+|^4]<\infty .
                                                                    \tag{1}
$$

初始普通桥 $\mu$ 读[未接场桥](current.md#在一份报告上同时保留所有割)中的两端绝对值窗、内盒端点及大盒内步列，不归一。路径 $\gamma$ 用下列任一组标记 $I^\gamma$，在试验以前选定。

* 全部带内访问点，每点只用一次。
* 由负端出发，在每个高度 $-d\le k\le d$ 首次入层的位置 $I_k$。每条桥共有 $2d+1$ 枚互异标记。

更一般地，可按步列确定带内访问点子集，只要每条桥都至少保留 $d$ 个不同位置。先把路径按 $I^\gamma$ 分类，只有有限种表。可先去掉总质量至多 $\epsilon$ 的若干表，留下表族 $\mathcal P$，其中 $\epsilon>0$ 是充分小的常数。

取 $L$ 充分大的固定常数，$m=L/t$，$\zeta=R^{-4}$。给定 $g$，解
$$
  \begin{aligned}
   F(g)&=\min_{\lambda\in\mathcal A}G_\lambda(g),&
   G_\lambda(g)&=\sum_{i\in S}\lambda_i(|g_i|^2+\zeta),\\
   \mathcal A&=\{\lambda\in[0,1]^S:
        \sum_{i\in I}\lambda_i\ge m\ \text{对全部 }I\in\mathcal P\}.
  \end{aligned}                                                     \tag{2}
$$
在确定的细网格上，每一小段用左端资料选择 (2) 的极小解作报告速率。沿用有限维线性规划按顶点编号破除平手。可以在某时刻把全部报告停下。

存在固定的 $a,b>0$，使以上试验以概率至少 $b$ 在某一时刻 $s$ 满足
$$
 \boxed{\begin{gathered}
     a/t\le F(g_s)\le 4a/t,\qquad \max_i|h_i(s)|\le1,\\
     \lambda\in\arg\min_{\lambda\in\mathcal A} G_\lambda(g_s),\qquad
     \sum_{i,j\in S}\lambda_i\lambda_j\|H_{ij}(s)\|^2
                                                    \ge b/t^2 .
 \end{gathered}}                                                     \tag{3}
$$
$h_i$ 为真实报告的实场。这里 $\lambda$ 可取为此时决定的下一段的速率，见后面的网格证明。

同一份报告和 $\lambda$ 上存在一份支撑于 $\mathcal P$ 的路径概率 $\nu$。记 $p_i=\nu\{i\in I^\gamma\}$。则
$$
 \boxed{\begin{gathered}
      p_i\le C |g_i(s)|^2+e_i,\qquad e_i\ge0,\quad\sum_ie_i\le C/t,\\
      \sum_{i\in I^\gamma}\lambda_i=m\quad(\nu\text{ 几乎处处}),\qquad
             \lambda_i>0\ \Longrightarrow\ p_i>0 .
 \end{gathered}}                                                     \tag{4}
$$
所有常数和概率下界一致于上述允许的表族。还可以在读资料以前用独立随机数选择去掉哪批表，使在 (3) 成功条件下
$$
                \mathbb E[\nu\mid\text{成功}]\le C\mu
                              \quad\text{作为桥测度}.              \tag{5}
$$
(5) 保留普通桥的步列、实际时间和到达次序。这里得到的是未给定报告的支配，不断言给定报告后 $\nu$ 等于其后验未接场桥。

## 最小费用必须增长

先不因三阶大小停下。以 $\sigma$ 表首次在网格时刻达到 $F\ge 3a/t$ 的时刻，未达到时置 $\sigma=t$，在 $\sigma$ 以后停读。试验由有界报告和有限次改变速率组成。对每个固定 $R$，网格误差可以取得任意小。事实上 $g,H$ 都是有限实场下光滑的后验矩组合。固定 $R$ 时它们及所需有限阶实场导数由自旋及 $U$ 的界给出全局上界。单段中各实场增量在条件二次均值下为 $O_R(\sqrt{\Delta s})$，其中 $\Delta s$ 是段长，常数一致于策略。各 $G_\lambda$ 及其最小值也有这一时间模。在整个时段的所有网格段上取最大增量，仍以概率趋一满足任意预定的正容差，因布朗鞅尾可对网格段求和。

在 $\sigma$ 前，左端的 $\sum_i\lambda_i c_i$ 至多 $3a/t$，故按创新鞅
$$
    \mathbb E|\mathbb E_\sigma U|^2
           =\mathbb E\int_0^\sigma\sum_i\lambda_i c_i(s)\,ds
           \le 3a+o(1).
$$
对 $a$ 充分小，由 (1) 及 $xy\le(x+y)^2/4$ 得
$$
             \mathbb E\operatorname{Cov}_\sigma(U^-,U^+)\ge c_0>0.
$$
若一直没达到门槛，则每个保留表的累计剂量都至少为 $mt=L$。由[路径上界 (1)](pass.md#自适应报告的分隔作用)，在此事件与 $\max_i|h_i(\sigma)|\le1$ 的交上，条件协方差的绝对值积分至多为
$$
            C e^{-cL}+\epsilon+
              \text{原桥出盒或端点不在内盒的质量}.
$$
最后的质量如[出盒证明](pass.md#必须有低剂量的穿越路)可用 $M$ 选大而控制。实场同时越一的概率至多 $C|S|e^{-c/t}=o(1)$，对整个试验时段取上确界也成立。于是依次选 $a$ 小、$M$ 大、$\epsilon$ 小、$L$ 大，因条件协方差有统一二阶矩，存在 $c_1>0$ 使
$$
          \Pr\{F(g_\sigma)\ge 3a/t\}\ge c_1 .                       \tag{6}
$$

## 同一割上的三阶费用

令 $\Lambda$ 为各点的 $\lambda_i$ 在每个颜色重复的对角阵，$C_s=\operatorname{Cov}_s(q,q)$。固定一段，整段用其左端的极小解，暂记为 $\lambda$。由[三阶漂移 (2)](filter.md#三阶漂移中的抵消)的可预测速率版本，
$$
   dg=H\sqrt\Lambda\,dW-C\Lambda g\,ds ,
$$
其中 $W$ 是创新，故
$$
 \begin{aligned}
    \operatorname{drift}(G_\lambda)
        &=\left(\mathcal H_\lambda-2(\Lambda g)^\top C(\Lambda g)\right)ds,
           \qquad
        \mathcal H_\lambda=\|\sqrt\Lambda H\sqrt\Lambda\|_{\rm HS}^2 ,\\
       d[G_\lambda]
        &=4|\sqrt\Lambda H\Lambda g|^2ds
                \le4G_\lambda\mathcal H_\lambda\,ds .
 \end{aligned}                                                       \tag{7}
$$
两次出现的 $\Lambda$ 正好相同。若先用整带费用、再只选一些位置报告，第二项通常失去符号。

取非减光滑函数 $\chi$，在 $(-\infty,1]$ 上为零，在 $[3,\infty)$ 上为一。用 $\chi(t F/a)$。在所选段的左端 $F=G_\lambda$，右端 $F\le G_\lambda$，故其期望增量至多是用 $\chi(t G_\lambda/a)$ 的期望增量。由 (7) 及 Itô 公式，后一增量至多为
$$
    C_\chi(t/a)\Delta s\,\mathbb E
       \left[\mathbf1_{\{a/t\le F(g_{s_-})\le 3a/t\}}
                                 \mathcal H_\lambda(s_-)\right]
          +O_{R,a,t}((\Delta s)^{3/2}) .
$$
这里先把 $\chi'$ 和 $\chi''$ 连同被乘的连续量在左端取值，再用其支撑限制 $F$，故无需控制门槛指示的时间模。仍用 (7) 的非正项。若在左端已达到停读门槛，则本段不计。

再设 $\sigma'$ 是以下两种情况首次出现的网格时刻，没有则取 $t$。

* 达到原来的停读门槛。
* 当前 $a/t\le F(g)\le3a/t$ 且所选极小解有 $\mathcal H_\lambda\ge b_0/t^2$。

可沿用同一份试验，先比较到 $\sigma'$。由 (1)，初值 $tF/a=o(1)$，故对以上增量求和得到
$$
                 \mathbb E\,\chi(t F(g_{\sigma'})/a)
                             \le C_\chi b_0/a+o(1).
$$
选 $b_0$ 充分小，使右端小于 $c_1/2$。由 (6)，第二种情况以概率至少 $c_1/2$ 出现。去掉越界场并减小常数，即得 (3)，甚至可把上界 $4a/t$ 换为 $3a/t$。若终点 $t$ 也作为最后一次检验点，则在该点只计算解。这里可在一个统一的细网格上处理有限多个表族。

## 取流

由 (2) 的线性规划对偶，
$$
     F=\max_{\pi\ge0}\left[
          m\|\pi\|-\sum_{i\in S}
                      \left(\sum_{I\ni i}\pi_I-c_i-\zeta\right)_+
                        \right].
$$
这里 $\pi$ 是表族上的非负测度。$m<d$，故目标当 $\|\pi\|\to\infty$ 时趋于负无穷。可以可测选取一个最优解。此时 $\|\pi\|\ge F/m\ge a/L$，令 $\nu=\pi/\|\pi\|$。除去 $\zeta$ 和括号正部所付总量至多
$$
            \frac{|S|\zeta}{\|\pi\|}+m=O(1/t).
$$
互补松弛给出 (4) 第二行，因为 $\lambda_i>0$ 时必有 $\sum_{I\ni i}\pi_I\ge c_i+\zeta>0$。将表概率抬回到该表条件下的初始桥，得到路径概率。

最后只考虑 $\mu$ 质量正的表。对每一种允许的 $\mathcal P$，记 $\bar\nu_{\mathcal P}$ 为上述成功条件下的平均表概率。取所有非负表函数 $w$，满足 $\int w\,d\mu\le1$。对每个 $w$，删去 $w>1/\epsilon$ 的表，质量至多 $\epsilon$，故
$$
       \min_{\mathcal P}\int w\,d\bar\nu_{\mathcal P}\le1/\epsilon .
$$
有限维极小极大给出一个表族分布 $p$，使 $\sum p(\mathcal P)\bar\nu_{\mathcal P}\le\mu/\epsilon$。为使该分布在成功条件下实现，初始抽取表族时按 $p(\mathcal P)$ 除以其成功概率再归一化。因每份成功概率至少为 $b$，随机化后仍有这一统一下界。按初始桥的条件律抬回，即得 (5)。

例如选首次入层表，成功后另取均匀高度 $k$。由 (4) 和 $|S|\le C R^2d$，
$$
       \nu\otimes\operatorname{Unif}\{
               R^2|g_{I_k}(s)|^2\le u\}\le C u+C/(td).
$$
同一份 $g$ 所选割内还必须出现 (3) 的三阶响应。此处仍没有给出三阶行在每个首达点的下界。
