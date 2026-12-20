# 同一批路径上的全部大尺度

## 一　结论

取[能带截断](band.md)的真实柱、$H_j=R_j-V_0$ 和受控插入
$$
        D_*=D(X_0,X_1)-D(X_{-1},X_0),\qquad
        \|D\|_\infty+\|M\|\le C_0 .
$$
以下仍按首值归一 $T$。写
$$
    Z_0=v_0(X_0),\qquad
    Z_j^\pm=v_j(X_{\pm j}),\qquad M_j=\max(Z_j^+,Z_j^-).
$$
固定 $0<\eta<1$。存在 $K_\eta<\infty$，对每列 $L\to\infty$ 及
$$
                (\log L)^{K_\eta}\le J_L\le L
$$
可以选取一个路径事件 $\mathcal A_L$，满足
$$
 \boxed{\begin{aligned}
     \mathbb E[D_*\mathbf1_{\mathcal A_L}]&=\mathbb E D_*+o(1),\\
     M_j-Z_0 &\ge (2-\eta)\log j
                     \qquad(J_L\le j\le L)\quad\text{在 }\mathcal A_L .
 \end{aligned}}                                                      \tag{1}
$$
可将 $J_L$ 向上取整。事件不依赖所用插入，只需给定柱和 $\eta,J_L$。第一行是带符号的期望，并不保证补集上绝对值的期望小。若有固定中心交换异常 $|\mathbb E D_*|\ge c_0>0$，则 $\Pr(\mathcal A_L)\ge c_0/(2C_0)-o(1)$。这是**同一批路径**在全部这些尺度上的约束，不需要预先约束端部对数配分。每个 $j$ 可由两侧中较高的一侧实现，并未指定在同一侧。

## 二　一个全程通用的集合

置
$$
          W(x)=\max_{0\le i\le L}v_i(x),\quad
          S_h=\{W\ge h\},\quad
          m_j=\min_{-j\le i\le j} W(X_i).
$$
[联合区域的谱界](band.md#四联合保留区域只付固定的谱代价)给出绝对常数 $C$，使所有实 $h$ 满足
$$
                          \|P_{S_h}TP_{S_h}\|\le C e^{-h}.           \tag{2}
$$
这里直接取该证明中的并集上限为 $L$、降低量为零。另由[同侧反向落差](ladder.md#二整个半段只付一次增量)有一个非负量 $B$ 满足
$$
     \mathbb E B\le C',\qquad m_j\ge Z_0-B,\qquad
       M_l\ge M_j-B\quad(1\le j\le l\le L).                          \tag{3}
$$
例如两侧各取 $Z_0$ 到 $Z_1^\pm$ 的正向损失 $(Z_0-Z_1^\pm)_+$，再加上所有 $1\le i<j\le L$ 的最大反向损失正部。第一步的均值由[落差指数矩](ladder.md#一反向落差的指数矩)在 $i=0$ 时控制，后者用该文 $m=1$ 的最大估计。

先在一个选出的尺度 $j$ 上置
$$
   w_j=(2-\eta/4)\log j,\qquad
   l_j=(\eta/8)\log j,\qquad h\in l_j\mathbb Z .
$$
下文只用 $l_j\ge1$ 的尺度。固定 $d>\log C+2$。定义矩形事件
$$
     E_{j,h}=\{m_j\ge h,\quad h-d\le Z_j^\pm\le h+w_j\}
$$
及其中 $M_j>h+w_j-l_j$ 的部分 $L_{j,h}$。不同 $h$ 的 $L_{j,h}$ 两两不交，记其并为 $\mathcal L_j$。则
$$
      \Pr(\{M_j-m_j\le w_j-l_j\}\setminus\mathcal L_j)
                                    \le C' e^{-j}.                   \tag{4}
$$
为证此点，按包含 $M_j$ 的 $(h+w_j-l_j,h+w_j]$ 选 $h$。若 $M_j-m_j\le w_j-l_j$，则 $m_j\ge h$，只可能另一端低于 $h-d$。把该低端再按不交区间
$$
                    [h-d-(a+1)l_j,h-d-a l_j),\quad a=0,1,\ldots
$$
分开。固定哪一端高，记相应高区间及低区间的单端概率为 $p_h^+,p_{h,a}^-$。令 $T_h=P_{S_h}T P_{S_h}$，则该低端的 $a_j$ 限制向量通过 $T_h^j$ 后的范数至多
$$
                 \exp\{-j(d-\log C+a l_j)\}\sqrt{p_{h,a}^-}.
$$
这是用 $a_j=\exp(j v_j)\sqrt{p_j}$ 和 (2)。高端对应范数至多 $\sqrt{p_h^+}$，因为按逐项正性删去全部区域限制后，平方范数正是两端同时在该区间的原路径概率，至多为单端概率。两范数相乘即为路径概率的上界。每个 $a$ 下，对 $h$ 求和时两组区间各自不交，用 Cauchy 再求几何级数得到 (4)。

## 三　交集上的定量采样

任取不同尺度 $j_1<\cdots<j_s$。对每个 $j_b$，选一个 $h_b\in l_{j_b}\mathbb Z$。将 $L_{j_b,h_b}$ 写成两个矩形事件之差，即 $E_{j_b,h_b}$ 减去将在两端同时要求的上界改为 $h_b+w_{j_b}-l_{j_b}$ 后的子事件。考虑各选其中一个矩形后的交集 $\mathcal E$，记 $j=j_1$，$h=h_1$。

整段 $[-j,j]$ 中共同的状态限制是 $S_{\max_b h_b}$。所有更大尺度上的其它限制，在给定 $X_j$、$X_{-j}$ 后可分别在两侧积分，给出相同且非负的端向量 $b_{\mathcal E}$。令 $b_{\mathcal E}$ 包含本尺度端点的上下界和公共状态限制，故可写成
$$
          b_{\mathcal E}(x)=a_j(x)e_{\mathcal E}(x),\qquad
           0\le e_{\mathcal E}\le1,\quad
           e_{\mathcal E}(x)=0\ \text{若 }v_j(x)>h+w_j .
$$
事实上 $e_{\mathcal E}$ 正是按一侧原条件路径施加该端与更外全部限制的概率。记
$$
              m_{\mathcal E}=\mathbb E e_{\mathcal E}(X_j),\qquad
              z_{\mathcal E}=\Pr(\mathcal E).
$$
用 $S=S_{\max_b h_b}$，$T_S=P_STP_S$，得
$$
    z_{\mathcal E}=\langle b_{\mathcal E},T_S^{2j}b_{\mathcal E}\rangle,
    \quad \|b_{\mathcal E}\|^2\le e^{2j(h+w_j)}m_{\mathcal E},\qquad
    \|T_S\|\le C e^{-h}.
$$
所以对某个 $\gamma=\gamma(\eta)>0$，
$$
          |\mathbb E[\mathbf1_{\mathcal E}D_*]|
                         \le C_{\eta,C_0}j^{-\gamma} m_{\mathcal E}.    \tag{5}
$$
确实若 $z_{\mathcal E}<m_{\mathcal E}/j$，直接用有界性。其余情形按[保留带的条件采样](band.md#五每个尺度都必须丢失一定质量)，取条带半宽 $r=j-1$，指数型斜率至多
$$
       \frac{2j(w_j+\log C)+\log j}{2(j-1)}
                            \le (2-\eta/8)\log r
$$
对充分大 $j$ 成立。受控插入常数不变，[定量采样](rate.md#一条带中的估计)给条件期望差至多 $C_{\eta,C_0}j^{-\eta/64}$，乘 $z_{\mathcal E}\le m_{\mathcal E}$ 即得 (5)。

现在对全部 $h_1,\ldots,h_s$ 求和。对固定的矩形选法，单侧路径在每个 $j_b$ 处都必须满足
$$
                  h_b-d\le v_{j_b}(X_{j_b})\le h_b+w_{j_b}.
$$
因此给定该路径每个 $h_b$ 至多有 $2+(w_{j_b}+d)/l_{j_b}\le C_\eta$ 种可能。按单侧原路径取平均，便得
$$
                        \sum_{h_1,\ldots,h_s}m_{\mathcal E}
                                     \le (C_\eta)^s .
$$
这一步只数单侧端点，而不用中心谱的总带数。对每个尺度的矩形取差，由 (5) 得
$$
 \left|\mathbb E[D_*\mathbf1_{\mathcal L_{j_1}\cap\cdots\cap\mathcal L_{j_s}}]
        \right|
             \le C_{\eta,C_0}(2C_\eta)^s j_1^{-\gamma}.              \tag{6}
$$

## 四　选取尺度并补齐其间位置

从 $j_1=J_L$ 开始，反复取 $j_{b+1}=\lceil j_b^{1+\eta/16}\rceil$，超过 $L$ 时停止。尺度个数 $m$ 至多是 $C_\eta(1+\log\log L)$。对所选尺度的全部非空子集作包含排除，由 (6) 得
$$
       \left|\mathbb E[D_*\mathbf1_{\cup_{b\le m}\mathcal L_{j_b}}]\right|
                 \le C_{\eta,C_0}(1+2C_\eta)^m J_L^{-\gamma}=o(1),
$$
最后一步取 $K_\eta$ 足够大。用 (4) 从补事件中再去掉各个所选尺度上 $M_j-m_j\le w_j-l_j$ 的部分，去掉的总概率是 $o(1)$。由 (3) 还可去掉 $B>(\eta/16)\log J_L$ 的部分。将余下事件记为 $\mathcal A_L$，已得 (1) 第一行。

若 $j_b\le j<j_{b+1}$，在此事件上有
$$
    M_j-Z_0\ge M_{j_b}-m_{j_b}-2B
          \ge (2-\eta/2)\log j_b\ge (2-\eta)\log j .
$$
末步用 $j<\lceil j_b^{1+\eta/16}\rceil$，最后一个区间也使用相同的下一尺度定义。因此 (1) 全部成立。

同样的证明可将所选尺度换成任意 $m$ 个位置，只要 $(1+2C_\eta)^m j_1^{-\gamma}\to0$；此时在这些位置有同一事件上的下界，未选位置还需另用 (3) 和相邻尺度比。本结果没有将不同尺度的落差作为独立事件，也未从同时成立推出各尺度的增量同样大。
