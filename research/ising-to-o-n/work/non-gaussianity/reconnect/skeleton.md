# 整个斜面读数在稀疏格线上的恢复

**研究推导，待复核。** 取[斜面反号条件](../positive/oscillation.md#一个静态条件)的零场三维最近邻球面原态，固定有限 $N\ge3$，偶周期磁化率端点 $\beta_*$。记
$$
 \ell(x)=x_1-sx_2,\quad j(x)=\lceil\ell(x)-b_0\rceil,\quad
 \Sigma=\{j=0\},\qquad |s|\le1/16,\quad b_0\in[0,1).
$$
即使读数任意联合使用整层自旋，若它和远处另一层的读数很接近，则必须可从任意一套足够密的格线恢复。以下估计不要求[有界乘积](factorfreq.md#结论)的项数条件。它给出反号的必要条件，尚未排除这种同时恢复。

## 稀疏的一组格线

取 $v=e_1+a e_2+b e_3$，$a,b\in\{0,1,-1\}$。用
$$
            (y,z)=(x_2-a x_1,x_3-b x_1)
$$
标记平行于 $v$ 的整格线。保留 $S\subseteq\mathbb Z^2$ 标记的所有线，记 $\Pi_S$ 为给定所保留自旋的条件期望。假定 $S^c$ 按最大范数距离一的邻接划分时，每个连通分支至多有 $A\ge1$ 个点。一个例子是取
$$
              S=\{y\equiv c\pmod L\}\ \cup\
                          \{z\equiv c'\pmod L\},
             \qquad L\ge2,\qquad A=(L-1)^2 .
$$

对 $\Sigma$ 上任意二阶函数 $f$，记 $h=(I-\Pi_S)f$。设 $U=\tau_v$，以 $\rho_h$ 表示 $\langle h,U^k h\rangle=\int e^{\mathrm i k\theta}\,d\rho_h(\theta)$ 所用的谱测度。对任意 $n\ge1$ 及圆周上可测集 $B$，有
$$
 \boxed{\qquad
       \rho_h\{n\theta\bmod 2\pi\in B\}
           \le C\big(1+e^{4\beta_* A}/n\big)
                        \frac{|B|}{2\pi}\,\|h\|^2 .
             \qquad}                                             \tag{1}
$$
这里 $|B|$ 是弧长。特别，当 $e^{4\beta_* A}\le n$ 时，对任意 $|\lambda|=1$，
$$
          \|f-\Pi_S f\|^2\le C\|U^n f-\lambda f\|^2.             \tag{2}
$$
故若单位向量满足 $\|U^n f+f\|\to0$，在上例中甚至取 $L=\lfloor c_0\sqrt{\log n}\rfloor$，$c_0>0$ 充分小，也能从密度趋零的格线恢复，误差对所有平移 $c,c'$ 一致。这里保留的是整条格线，尚未把每条线截回斜面。下文也给出允许格线弯折的估计。

## 给定分隔集后的两端相关系数

先取任意确定性保留集 $D\subseteq\mathbb Z^3$，写 $\Pi_D$ 为相应投影。把 $D^c$ 按原格最近邻划分为连通分支。取整数高度 $k(x)$，相邻两点的高度差至多一。要求每个分支 $C$ 在每个高度处的点数有限。记
$$
        b_i(C)=\#\{\{x,y\}\subset C: x\sim y,\
                                     k(x)=i,\ k(y)=i+1\}.
$$
假定每个分支朝两个方向均满足
$$
             \sum_{i\ge0}e^{-4\beta_* b_i(C)}
              =\sum_{i<0}e^{-4\beta_* b_i(C)}=\infty .
$$
空切口计 $b_i(C)=0$，故有界分支自动满足所需条件。对整数 $l<r$，置
$$
         H=\inf_C\sum_{i=l}^{r-1} e^{-4\beta_* b_i(C)} .
$$
若无分支，则视为无穷大。取 $F,G$ 分别只读 $D\cup\{k\le l\}$、$D\cup\{k\ge r\}$ 中的自旋。记 $F^\circ=(I-\Pi_D)F$，$G^\circ=(I-\Pi_D)G$。则
$$
 \begin{aligned}
         |\langle F^\circ,G^\circ\rangle|
                  &\le e^{-H}\|F^\circ\|\,\|G^\circ\|,\\
 (1-e^{-H})(\|F^\circ\|^2+\|G^\circ\|^2)
                  &\le \|F-G\|^2 .
 \end{aligned}                                                    \tag{3}
$$
后一式由前一式及正交投影立即得到。每个分支的有效切口可在不同位置，保留集无需平移不变。

**单个分支。** 给定 $D$，先限制到分支的一段有限高度，取两端任意边界条件。逐层为非齐次 Markov 链。给定第 $i$ 层为 $u$，第 $i+1$ 层为 $w$ 的转移律为
$$
   P_i(u,dw)=
        \frac{e^{J_i(u,w)}\,d\nu_i(w)}
             {\int e^{J_i(u,w')}\,d\nu_i(w')},\qquad
                          |J_i|\le \beta_* b_i(C).
$$
这里 $\nu_i$ 吸收层内作用、保留集给出的外场及后方各层积分。将两个不同 $u,u'$ 的密度相比即得
$$
            P_i(u,\cdot)\ge e^{-4\beta_* b_i(C)}P_i(u',\cdot) .
$$

记 $\epsilon_i=e^{-4\beta_* b_i(C)}$。改变较低的一端边界时，转移核不变，每过一层，总变差至少缩小到原来的 $1-\epsilon_i$ 倍。另一端反向同理。由两个发散条件，有限窗口的律收敛到与两端边界无关的唯一极限。对有限多个分支同时在外侧截断，DLR 给出的各段在给定其外部时独立，送截断到无穷即知给定 $D$ 后各分支独立，且各自仍是上述 Markov 链。这里也可对无限分支中任意有限段直接用总变差收敛传递相邻层的条件核界和 Markov 性。

记边缘为 $\mu_i$。对 $u'$ 按 $\mu_i$ 积分给 $P_i(u,\cdot)\ge\epsilon_i\mu_{i+1}$。故去掉此部分后的归一化转移仍把 $\mu_i$ 送到 $\mu_{i+1}$。它在二阶范数下为收缩，因而 $P_i$ 在零均值二阶空间上的范数至多 $1-\epsilon_i$。若 $\epsilon_i=1$，该范数为零。连乘后，给定本分支高度至多 $l$ 的资料，预测高度至少 $r$ 的任何中心化读数，范数至多为原来的
$$
         \prod_{i=l}^{r-1}(1-\epsilon_i)
                            \le \exp\left(-\sum_{i=l}^{r-1}\epsilon_i\right)
$$
倍。

**任意联合读数。** 固定已给的 $D$ 上资料。两端的条件转移是各分支条件转移的张量积。把有限多个分支的每个二阶空间分为常数与正交补，所有非常数的张量块都至少有一个因子给出 $e^{-H}$，不同块的像仍正交。取闭包即得任意个分支的同一收缩界。最后在给定 $D$ 的概率上应用再积分，用 Cauchy 即得 (3)。整个论证只在 $D^c$ 的各个分支内要求相邻高度差至多一，允许对不同分支任取高度原点。

## 平行格线的谱

回到 (1)，取 $D$ 为保留的格线。原格相邻点的标记在最大范数下至多相差一，故每个分支的标记至多有 $A$ 个。以 $x_1$ 为分支高度，单个切口至多有 $A$ 条跨边，因为只有第一轴的边跨过。格线 $(y,z)$ 和斜面相遇处满足
$$
              b_0-1<(1-a s)x_1-s y\le b_0 .
$$
同一分支的 $y$ 振幅至多 $A-1$。因此可对每个分支平移高度原点，使其在 $\Sigma$ 的全部点落在 $[0,2A+2]$ 内。即使分支不是整格线的并，也可对同一标记连通块所含的所有分支使用相同原点。这样平移 $nv$ 便将斜面的高度区间平移 $n$。

因 $U$ 与 $\Pi_S$ 对易，由 (3) 对每个正整数 $t$ 有
$$
       |\langle h,U^{tn} h\rangle|
          \le \exp\big(-e^{-4\beta_* A}(tn-2A-2)_+\big)\|h\|^2 .
$$
双边系数绝对和至多 $C(1+e^{4\beta_* A}/n)\|h\|^2$。这里常数允许依赖固定的正 $\beta_*$。求 Fourier 级数给出 (1)。取以 $\lambda$ 为中心、充分短的固定弧，则在 $e^{4\beta_* A}\le n$ 时弧外质量至少为 $\|h\|^2/2$。由 $\|(U^n-\lambda)h\|\le\|(U^n-\lambda)f\|$ 得 (2)。

## 转移的近本征向量

取满足[整层 Markov 性](../cascade/markov.md#结论)的截距，令 $T=P_v$ 为[斜面转移](../cascade/ritt.md#同一张斜格面)。若 $\|f\|=1$，$|\lambda|=1$，记 $\epsilon=\|(T-\lambda)f\|$。则
$$
      \|\tau_{nv} f-\lambda^n f\|^2
        =2-2\operatorname{Re}\big(\bar\lambda^n\langle f,T^n f\rangle\big)
                             \le 2n\epsilon .
$$
因此可用 (3) 处理更一般的保留集。取高度为 $j(x)$，给定正整数 $n$ 满足 $r=\lfloor n\ell(v)\rfloor\ge1$。若从 $l=0$ 到 $r$ 对每一分支有上面的 $H\ge1$，则
$$
             \|f-\Pi_D f\|^2\le C n\epsilon .                      \tag{4}
$$
例如每个切口至多有 $A$ 条跨边时，可取 $n=\lceil 2e^{4\beta_* A}\rceil$。若 $\lambda=e^{\mathrm i p}$、$p\to0$ 且 $\epsilon=o(|p|)$，对任意固定的 $A$ 都有残差平方 $o(|p|)$。这项估计也适用于平行格线，此时可直接取 (2) 所需的步数，按第一坐标计算跨边。
