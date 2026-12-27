# 多个局部对称的联合信息

**伸缩不动场上的推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，任一伸缩不动磁聚点。取[完整物理共形表示](../fixed/group.md)的真空空间 $\mathcal K$、径向能量 $D$、磁空间 $\mathcal H$，以及[全局紧交换群](../comparison/symmetry.md#从有限表取出酉) $G$。其共同不动空间是 $\mathcal H$，群在每个物理盘代数上按 $\alpha_g=\operatorname{Ad}g$ 作用，和 $D$ 及保定向相似变换对易。取
$$
            d=\Delta,\qquad b=2\Delta_2 .
$$
由[全空间首层 (1)](../screening/low.md#结论)及[全部非磁荷的下界 (1)](../pairball/charge.md#结论)，$D$ 在真空正交补上至少为 $d>1/2$，在 $\mathcal H^\perp$ 上至少为 $b>2$，且 $b<3$。以下结论在有此输入的各场上一致，不用 W。

## 多孔结论

给定有限个开盘 $B_i$，半径 $r_i$，每个同心扩到半径 $R_i$ 后仍与其它原盘正离。还可带任意一份位于各扩盘外的物理远端代数。各方只在时间零面取空间区域及其发展，扩大到边界时取内部耗尽。记 $M$ 为原盘代数和远端的并代数，$\omega$ 为真空态，$s_i=r_i/R_i$。以下先令 $\max_i s_i$ 充分小。

在第 $i$ 孔单独做 $\alpha_{g_i}$，其它孔和远端保持恒等，在 $M$ 上得到交换的作用。确实可在每孔稍大的开集中用[局部实现 (1)](../screening/local.md#取掉远框外的相位)，也可用[正距的正规乘积](../cofinal/experiment.md)。若用前一方法，把小盘放在同心正方片内，所取实现支撑可在 $2r_i$ 以内。是否为群作用、各孔是否交换只需在各个生成元上检查。以 $\omega_{\mathbf g}$ 表这样改变后的态。用任意各自独立的有限概率表选 $g_i$，平均态为 $\overline\omega$。有
$$
 \boxed{\qquad
       E_{\mathbf g}D(\omega_{\mathbf g}\Vert\overline\omega)
                      \le C\sum_i s_i^{2b},\qquad
       \sup_{\mathbf g}\|\omega_{\mathbf g}-\omega\|_{M_*}
                      \le C\left(\sum_i s_i^{2b}\right)^{1/2}.
        \qquad}                                                     \tag{1}
$$
$D(\cdot\Vert\cdot)$ 表量子相对熵。第一项是所选局部群成员和整份量子读数之间的 Holevo 信息，第二项允许任意纠缠收缩检验。常数与孔数、排列、群元个数和输出维数无关。第二项不预设选择群元的概率。这里用了 $2b=4\Delta_2>4$。例如 $N$ 只等大孔可同时做不同的变换，联合态误差按 $\sqrt N s^b$ 计。

另有单孔的相对比较。令 $s=r/R$，取内盘和半径 $R$ 的外部，或其子代数，$\pi$ 为两端各自真空边缘的乘积态。对每个 $N>0$、$\eta>0$，一切联合效果 $0\le F\le1$ 满足
$$
 \boxed{\begin{aligned}
       |\omega(F)-\pi(F)|
          &\le C_{N,\eta} s^{d-\eta}\pi(F)+C_{N,\eta}s^N,\\
       |\omega_g(F)-\omega(F)|
          &\le C_{N,\eta} s^{b-\eta}\pi(F)+C_{N,\eta}s^N .
 \end{aligned}}                                                     \tag{2}
$$
两式的加性尾可取任意固定次幂。第二式特别可将 $\pi(F)$ 换成 $\omega(F)$，由第一式取小 $s$ 即可。这里的远端不含盘与远端之间的控制圈。

## 带权矩阵和低能近似

只看一只盘。对内盘和远端分别取任意有限矩阵输出，密度记为 $p_g$，未变换的为 $p$。边缘不随 $g$ 改变，写作 $q_1,q_2$，在各自支撑上算，置 $q=q_1\otimes q_2$。记
$$
 \|a\|_{(q,2)}=\|q^{-1/4}a q^{-1/4}\|_2,\qquad
 \|a\|_{(q,\infty)}=\|q^{-1/2}a q^{-1/2}\|_\infty.
$$
右侧为未归一矩阵迹下的 Schatten 范数，分别对 $q_i$ 也如此定义。两范数对简单张量都乘开，且 $\|a\|_1\le\|a\|_{(q,2)}$。

将两端**分别**送到单位盘与其对易侧，输出为 $\Phi_1,\Phi_2$。对 $M_1$ 的模算子 $\Delta_M$，置
$$
   L_1(B)=\Delta_M^{1/4}\Phi_1(B)\Omega,\qquad
   L_2(C)=\Delta_M^{-1/4}\Phi_2(C)\Omega .
$$
按[两盘矩阵式 (3)](../membrane/quarter.md#两盘的带权矩阵估计)及[对易侧缩放 (3)](../cofinal/filter.md#远端低能表)，有
$$
   \operatorname{Tr}p_g (B\otimes C)
      =\langle g L_1(B^*),s^{D} L_2(C)\rangle,\qquad
       \|L_i(B)\|\le\|q_i^{1/4} B q_i^{1/4}\|_2.                   \tag{3}
$$
这里 $g$ 保真空和盘，故与模群对易。内积第二槽线性。以 $P$ 表 $\mathcal H$ 的投影，把 $s^D$ 换成 $s^D P$ 得 $p_0$，即第一侧先按群 Haar 平均后的密度，真空项恰为 $q$。由 (3) 在两边各用一份加权正交基求和，按[统一径向热迹 (1)](../copy/purity.md#结论)，
$$
  \|p_g-p_0\|_{(q,2)}
          \le\|s^D(1-P)\|_{\rm HS}\le C s^b .
                                                                    \tag{4}
$$
同样将 (3) 中径向能量大于任意固定 $K$ 的项全部去掉只损 $C_K s^K$。这一结论对 $p_0$ 也成立。

### 有界的对侧矩阵元

对 $D$ 能量至多 $K$ 的单位向量 $\xi$，考虑
$$
            f(B)=\langle L_1(B^*),\xi\rangle .
$$
也可用第二端的线性泛函 $\langle\xi,L_2(C)\rangle$。将泛函写成矩阵迹的密度，仍记作 $f$，于是 $\|f\|_{(q_1,2)}\le1$。对任意小的 $\lambda>0$ 及任意 $N>0$，可找矩阵 $f'$，
$$
       \|f-f'\|_{(q_1,2)}\le C s^N,\qquad
                         \|f'\|_{(q_1,\infty)}\le C s^{-\lambda}.
                                                                    \tag{5}
$$
常数可以依赖 $K,N,\lambda$。另一端同理。

确实在[远端低能表 (3)](../cofinal/filter.md#远端低能表)取 $l=K$，半径 $R'=s^{-\lambda/(1+K)}$，插值带 $L$ 足够大使 $\lambda(L-K)/(1+K)\ge N$。模共轭固定的实向量和它们的复线性组合都可用，因模共轭与径向能量谱投影对易。遂有 $Y\in M_1'$，模向量 $\Delta_M^{-1/4}Y\Omega$ 距 $\xi$ 至多 $Cs^N$，算子范数至多 $C(R')^K$。用它代入 $f$，按 (3) 得第一式。新泛函恰为 $\omega(\Phi_1(B)Y)$。自伴 $Y$ 在 $B\ge0$ 时的绝对值至多 $\|Y\|\operatorname{Tr}q_1B$，一般情形拆实虚部，故有第二式。另一端用模共轭交换两侧。低能带有限且 $L$ 可任意大是 (5) 能同时保留两项的原因。

### 一份全体变换可用的参考态

先取 $K>N>3$。在 (3) 的低带展开中用 $D,P$ 的共同正交本征基。每项是两个上述泛函的乘积乘 $s^e$，$e$ 为该项能量。$g$ 可以移到基向量上，仍在同一能带。真空项原样保留，其余按 (5) 用 $\lambda=\eta/2$，$0<\eta<d$。固定带上的项数按[径向秩 (1)](../copy/purity.md#结论)有统一上界。于是对 $p_g-q$ 得到自伴矩阵 $a_g$，满足
$$
       \|p_g-q-a_g\|_{(q,2)}\le C_{N,\eta}s^N,\qquad
          \|a_g\|_{(q,\infty)}\le C_{N,\eta}s^{d-\eta}.
                                                                    \tag{6}
$$
可以将近似取自伴部，因两范数均不变于伴随。对 $p_g-p$ 相同的近似只展开非磁部分，第二项改成 $Cs^{b-\eta}$。这已给 (2) 的有限输出形式。

对 $p_0-q$ 只取磁部分得到 $a_0$。取固定 $N=4$ 及 $\eta=1/4$，令
$$
                        \sigma=q+a_0-(\operatorname{Tr}a_0)q .
$$
由 (6)，$\lvert\operatorname{Tr}a_0\rvert\le C s^4$。于是对充分小的统一 $s$，
$$
       \tfrac12 q\le\sigma\le 2q,\qquad
        \operatorname{Tr}\sigma=1,\qquad
        \sup_{g}\|p_g-\sigma\|_{(q,2)}\le C s^b.                     \tag{7}
$$
末项用 (4) 和 $b<3$。只要求 $\sigma$ 与 $q$ 可比，真实群平均 $p_0$ 不需要有这样的下界。

## 先对单孔取任意有限表

对任意有限概率表 $\mu$，写 $\bar p=\sum\mu(g)p_g$。用[相对熵二次上界 (1)](../cofinal/filter.md#补片相对熵的对称估计)的矩阵证明及 (7)，
$$
 \begin{aligned}
     \sum_g\mu(g)D(p_g\Vert\bar p)
       &=\sum_g\mu(g)D(p_g\Vert\sigma)-D(\bar p\Vert\sigma)\\
       &\le\sum_g\mu(g)\|p_g-\sigma\|_{(\sigma,2)}^2
        \le 2\sum_g\mu(g)\|p_g-\sigma\|_{(q,2)}^2\le C s^{2b}.
 \end{aligned}                                                      \tag{8}
$$
第三项的不等式由 $\sigma^{-1/2}\le\sqrt2 q^{-1/2}$，在左右两槽各用一次。二次上界的证明沿 $(1-t)\sigma+t p_g$ 积分，不要求 $p_g$ 忠实。

从有限矩阵返回两端代数，用[物理开区的共同有限输出](../pulserow/physical.md#开区中的共同有限输出)、[乘积的共同实现 (4)](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)和[同一份相对熵测试表](../cofinal/effect.md#同时实现有限张状态表)。具体地，在两端分别选有限输出以强星逼近给定有限张量和内的所有因子，并对乘积和平方同时使用。相对熵取有限多二次式的下界再逼近，因此同一对输出可逼近 (8) 左侧的全部项。两侧在正距下有正规乘积表示，故 (2) 的联合效果可以用矩阵效果直接逼近，在 $\pi,\omega,\omega_g$ 下同时取极限。也可先对效果平方根用单位球的有限张量和强星逼近，再用[两态同时的矩阵收缩实现](../membrane/quarter.md#一枚同时读两盘的算子)并取其平方。外端无界时只须按内部开区耗尽。因此 (2) 在物理空间成立，(8) 给 (1) 中第一项的单孔界。

## 独立选择各孔群元

对 $M$ 上的任意一份有限量子输出 $W$，把各孔的独立输入 $g_i$ 当作经典寄存器。链式和数据处理给
$$
     I((g_i)_i:W)=\sum_i I(g_i:W\mid g_{<i})
        \le\sum_i I(g_i:W,g_{>i}\mid g_{<i})
        =\sum_i I(g_i:W\mid g_{\ne i}).
$$
最后一项逐项至多 $C s_i^{2b}$。确实在固定其它孔的输入时，可把对它们的共轭并到输出中，因这些作用与第 $i$ 孔的作用交换。全部其余孔和远端仍在该扩盘之外，故适用单孔的 (8)。如上取共同有限输出即得 (1) 第一项。

最后固定目标 $(g_i)_i$。各孔独立均匀选取 $g_i^{k_i}$，$0\le k_i<m$。已得的信息界和 Pinsker 给
$$
       E_{\mathbf k}\|\omega_{(g_i^{k_i})}-\overline\omega\|^2
                              \le 2C\sum_i s_i^{2b}.
$$
把每个指数同时循环加一，所得向量仍均匀。除去至少一处回绕的概率至多 $\#\{i\}/m$，两个态之差的范数恒为 $\|\omega_{\mathbf g}-\omega\|$，因为两者是同一个自同构作用在 $\omega_{\mathbf g},\omega$ 上。三角不等式后令 $m\to\infty$ 即得 (1) 第二项。这里先固定任意有限孔数，所得上盖对它一致。

此处只将不同孔之间以及孔与远端的**物理量子联合读数**放进 $M$。若同时读取每个孔紧贴边缘的全部余面角，真实支撑扩大到控制圈，(1) 中按 $r_i/R_i$ 的衰减不能直接沿用。
