# 由原格法向流在能带中读出全部整数荷

**研究推导，待复核。** 用[整块 Ward 式](slab.md)和[原格局部读数空间](../current/space.md#正时间反射空间的读法)。$R\to\infty$，$0<b_R\le\beta_\chi$。令 $\xi_R=D_{F_R}\Omega$ 是有界磁角函数的正时间反射向量，每个 $F_R$ 有同一固定总荷 $q$。假定
$$
 \begin{aligned}
     &F_R\text{ 的时间及空间支撑在半径 }O(R)\text{ 内},
        \qquad \log(2+\|F_R\|_\infty)\le C R^p
                                \quad\text{某个固定 }p<\infty,\\
     &\sup_R\|\xi_R\|<\infty,\qquad
                 \|(1-P_{\lambda/4})\xi_R\|\longrightarrow0 .
 \end{aligned}                                                       \tag{1}
$$
$P_{\lambda/4}$ 为固定小**原格**能量投影，$\lambda$ 见前引 Ward 式。全部具有有限物理能量紧尾的序列满足此项。中性可减真空。允许 $F_R$ 为[正质量短读数](local.md)或[零质量全部类时窗](shrink.md)给出的词。

## 读数与结论

令 $\chi,\phi$ 按[整块的设置](slab.md)，再取固定 Gevrey 二阶实时间窗 $g$，支在 $(-c,c)$，积分一。记
$$
          Q[S]=\int g(t)\alpha_{St}\big((Q_{\chi,S})_\phi\big)\,dt.
$$
其原始输入只有法向角流 $B_t$ 在空间窗 $\chi(x/S)$ 内的和，和格步时间转移的谱函数。固定 $h$ 实光滑、$0\le h\le1$，在 $[0,\lambda/2]$ 为一，支在 $(-\lambda,\lambda)$。取有界自伴算子
$$
             \mathscr Q_R=h(H)
                   \left[\frac1{N_R}\sum_{j=1}^{N_R} Q[S_{R,j}]\right]h(H).
                                                                    \tag{2}
$$
在以下任一情形，可取与具体 $F_R$ 及 $q$ 无关的尺度，使
$$
 \boxed{\qquad
          \|(\mathscr Q_R-q)\xi_R\|\to0,\qquad
       \| (e^{i s\mathscr Q_R}-e^{i s q})\xi_R\|\to0 .
           \qquad}                                                  \tag{3}
$$
第二项在 $s$ 的紧集上一致。

1. 每个 $m_R=m_{\rm ax}(b_R)>0$。不假设柱界，只须一枚窗，$N_R=1$。可取 $S_{R,1}=\lceil e^R(1+m_R^{-2})\rceil$。若 $R m_R\ge c_0>0$ 且给定 (1) 的 $p$，也可取 $S_{R,1}=\lceil R^{2p+5}\rceil$。
2. [临界标准柱曲率](../insertion/period.md)统一有界。包含每个格距都正处于 $\beta_\chi$ 的情形。可取 $S_{R,j}=2^{j-1}\lceil e^R\rceil$，$N_R=\lceil\exp(e^R)\rceil$。若限制到系数和 $e^{o(R)}$ 的词，可改用 $S_{R,1}=\lceil R^4\rceil,\ N_R=\lceil e^R\rceil$。上述极大尺度只为同时覆盖 (1) 的整类增长。

这是先在每格上对不同距离作真实时间平滑及空间截断，再与给定的正时间代表比较。此处允许窗的物理半径增长。没有将这些窗视作某个固定有界区域内的连续极限场，也没有把大窗本身直接通过仅给紧支误差的规范比较。

## 真空代价

设 $W=O(R)$ 为块厚度上界，同时覆盖空间范围。选 $W\le S^{1/3}$。因为 $B_t$ 的原格上确界有界、$\chi$ 支撑面积为 $O(S^2)$，$\|Q_{\chi,S}\|\le C S^2$。从真空出发只取中性反号奇子空间，[谱底](../mass/threshold.md#谱的下限)至少 $2m_R$。又 $|\widehat g(u)|\le C e^{-c'\sqrt{|u|}}$。在 $E\le2$，
$$
             e^{WE}|\widehat g(S E)|\le C e^{-c''\sqrt{S E}},
$$
故
$$
              \|e^{WH} Q[S]\Omega\|
                        \le C S^2 e^{-c''\sqrt{2 S m_R}} .           \tag{4}
$$
第一种选取使其乘 (1) 的上确界仍趋零，包括 $m_R$ 特别小的情形，因为 $S m_R\ge e^R\max(m_R,m_R^{-1})$。

在第二种情形，[单键能带 (1)](band.md)及面积求和给
$$
       \|P_u Q_{\chi,S}\Omega\|\le C S^2 u^2\qquad (0<u\le2).
$$
由上述时间窗口在每个能带的界，记 $v_S=e^{WH} Q[S]\Omega$，得到
$$
        \|P_u v_S\|\le C\min(1,(Su)^2),\qquad
        \|(1-P_u)v_S\|\le C_l(1+S u)^{-l}
                                    \qquad(l\ge0).
$$
后一式只需从 $u\vee S^{-1}$ 起按二进求和。两半径 $S\le S'$，在 $u=(S S')^{-1/2}$ 切开，得
$$
                   |\langle v_S,v_{S'}\rangle|\le C S/S'.
$$
故任意 $N$ 个逐次至少加倍的半径上，平均向量范数至多 $C/\sqrt N$。第二种选取使其乘 (1) 的上确界仍趋于零。这里用的是向量平均，单个临界大窗的真空范数并未要求消失。

## 撤去左端限制

写 $\bar Q$ 为 (2) 的中间平均。直接在[整块式 (1)](slab.md)中先取各自的时间平均，再取空间半径平均，由 $\|D_{F_R}\|\le\|F_R\|_\infty$ 及前节真空代价，
$$
                  \|P_\lambda(\bar Q-q)\xi_R\|\to0 .
$$
由[能量变化式 (2)](implement.md#角速度算子的能量变化)，每个 $Q[S]$ 满足 $\|[H,Q[S]]\|\le C$，因为 $\chi(x/S)$ 的二维离散梯度二范数一致有界。谱函数 $h$ 用 Fourier 反演给 $\|[\bar Q,h(H)]\|\le C_h$，与最大半径无关。对能量不超过 $\lambda/4$ 的输入，$h$ 与一之差只读能量差至少 $\lambda/4$ 的跳跃。于此
$$
                  \|[\bar Q,h(H)]P_{\lambda/4}\|
                        \le C_l \min_j S_{R,j}^{-l}
                                      \quad(l\text{ 任意}).
$$
事实上对每个 $Q[S]$ 在转移变量中另乘光滑切口，于 $|\omega|\le\lambda/8$ 为零、$|\omega|\ge\lambda/4$ 为一。该切口乘 $\phi(\omega)\widehat g(\pm S\omega)$ 连同前两阶导数为任意幂小，傅里叶核一范数也如此，足以支付 $O(S^2)$。由 (1) 得 $[\bar Q,h(H)]\xi_R\to0$。用
$$
      (\mathscr Q_R-q)\xi_R
         =h(H)^2(\bar Q-q)\xi_R+h(H)[\bar Q,h(H)]\xi_R
                                     +q(h(H)^2-1)\xi_R
$$
即证第一式，第二式由谱定理。使用光滑的两端截断是为了避免给最大半径的荷算子范数乘一份没有速度的高能尾。

## 连续转移子空间

对[连续转移子空间](../current/space.md#正时间反射空间的读法)中的每个固定总荷 $q$，这些酉群在共同超积上作用为 $e^{isq}$。确实由任意固定正时间再平移过的代表有 (1) 最后一项，即使沿超滤读也是如此。它们的线性包在该子空间稠密。$e^{is\mathscr Q_R}$ 的范数一，故结论传给闭包。可对整数荷直和同时使用相同的 $\mathscr Q_R$。因此相异荷的连续子空间不能由与这一整族极限酉都交换的非零有界交织算子相连。对无界算子本身，(3) 的第一项只在所写代表上使用，未在所有零范数序列上定义其超积。
