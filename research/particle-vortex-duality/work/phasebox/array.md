# 稀有投影的方阵与恒源切线态

**条件定理，研究推导待复核。** 在实时间全荷网内写一个不选择化学势的真空实验，作为[局部正规性 (1)](rare.md#内区的一个条件)的另一输入。用原齐次 GG，每份 $R$ 先有实际可微点或指定单侧连续真空 $\omega_R$，能量 $K_R=RH_R^{\rm phys}$。本页的 $K_R$ 恒为无偏物理能量乘 $R$。

## 固定盒和一整张方阵

取有界开盒 $C$，平移步长 $d$ 足够大，使 $C$ 的各个 $d\mathbb Z^2$ 副本严格类空分离。写
$$
      I_N=\{1,\ldots,N\}^2,\qquad
      P_j=\alpha_{0,dj}(P),\qquad
      S_N(P)=\sum_{j\in I_N}P_j ,
$$
其中 $P\in\mathcal F_R(C)$ 为正交投影。由[类空强交换](../lattice/wedgeall.md#结论)，同一方阵的这些投影可同时测量。以下 $\|\,\cdot\,\|$ 均为全整数荷空间上的算子范数。对 $\beta,s>0$ 置
$$
 \begin{aligned}
  D_R(\delta;\beta,s)
      &=\limsup_{N\to\infty}\sup_{\omega_R(P)\le\delta}
          N^{-2}\log\big\|e^{-\beta K_R}e^{sS_N(P)}
                                             e^{-\beta K_R}\big\|,\\
  D(\beta,s)&=\lim_{\delta\downarrow0}\limsup_R
                                               D_R(\delta;\beta,s).
 \end{aligned}
$$
总有 $0\le D(\beta,s)\le s$。下面的判据仍未在 GG 证明。

以下第一项足够。第二项与第三项等价，任一项均蕴含第一项。

* 对一个固定 $s_0>0$ 及一列 $\beta\downarrow0$，$D(\beta,s_0)=0$。
* 对任意固定 $\beta,s>0$，$D(\beta,s)=0$。
* 取一个固定 $\beta>0$。对每个 $0<\theta\le1$，
  $$
   \boxed{\qquad
      \lim_{\delta\downarrow0}\limsup_R\limsup_{N\to\infty}
       \sup_{\substack{\omega_R(P)\le\delta,\ J\subset I_N\\
                                |J|\ge\theta N^2}}
       \left\|e^{-\beta K_R}\prod_{j\in J}P_j
                                  e^{-\beta K_R}\right\|^{1/|J|}
                        =0 .\qquad}                               \tag{1}
  $$
  即只需测真空中罕见的**同一**局部事件，并要求同时命中预定正比例位置时每个位置的因子趋零。允许不同 $N,R$ 各自选取这个事件。此式若对一个正 $\beta$ 成立，对所有正 $\beta$ 均成立。

这些条件蕴含对每个 $E<\infty$，
$$
  \boxed{\quad
    \lim_{\delta\downarrow0}\limsup_R\limsup_{N\to\infty}
       \sup_{\substack{\omega_R(P)\le\delta\\ \rho(K_R)\le EN^2}}
                                    N^{-2}\rho(S_N(P))=0 .
  \quad}                                                          \tag{2}
$$
$\rho$ 为任意正规态。下文允许只在中性投影上检验，用于同样受内部旋转不变性约束的态。

## 同时命中的两种表达

因为 $e^{sS_N(P)}\ge e^{s|J|}\prod_{j\in J}P_j$，以第二项固定 $\beta,s$ 即知 (1) 左边至多 $e^{-s}$。再送 $s$ 到无穷即可。若 (1) 仅在一个正留白成立，更大的留白由收缩直接得到。若改为较小的 $\beta'=\lambda\beta$，$0<\lambda<1$，对投影 $B=\prod_{j\in J}P_j$，有
$$
      \|e^{-\lambda\beta K_R}B e^{-\lambda\beta K_R}\|
       =\|B e^{-2\lambda\beta K_R}B\|
       \le\|B e^{-2\beta K_R}B\|^\lambda .
$$
在 $B$ 的像上取单位向量的谱概率，用 Jensen 即得。故 (1) 在每个正留白均成立。

反过来，同一张表有
$$
         e^{sS_N(P)}\le e^{s\theta N^2} I+
                      e^{sN^2}\sum_{|J|\ge\theta N^2}
                                                \prod_{j\in J}P_j .
$$
和中至多 $2^{N^2}$ 项，按 (1) 选 $\delta$ 后每一项夹持后的范数至多 $e^{-(s+1)N^2}$，只须把每个命中位置的因子压到 $e^{-(s+1)/\theta}$ 以下。故 $D(\beta,s)\le s\theta$。送 $\theta\downarrow0$ 得到第二项。本论证没有从单一剂量上界推出任意大剂量上界。

## 撤去正时间

令 $P_L^R=\mathbf1_{K_R\le L N^2}$，$L>0$。对于能量满足 $\rho(K_R)\le EN^2$ 的正规态，压到此带外的质量至多 $E/L$。有限带内任意单位向量 $v$ 有
$$
 s_0(v,S_N(P)v)
   \le\log(v,e^{s_0 S_N(P)}v)
   \le 2\beta L N^2+
                  \log\|e^{-\beta K_R}e^{s_0 S_N(P)}e^{-\beta K_R}\| .
$$
在 $\rho$ 处先压两端至该带再去截断，因 $N^{-2}S_N(P)$ 是收缩，误差至多 $2\sqrt{E/L}$。所以 (2) 左边至多
$$
                  2\sqrt{E/L}+\frac{2\beta L+D(\beta,s_0)}{s_0}.
$$
按第一项先送 $\beta\downarrow0$，随后 $L\to\infty$ 即得 (2)。也可按固定 $\beta$ 先送 $s_0$ 到无穷，只需 $D(\beta,s_0)=o(s_0)$。

还能去掉 $L$ 的损失，直接将 (2) 左边估为
$$
                        \frac{2\beta E+D(\beta,s_0)}{s_0}.          \tag{4}
$$
写 $B=\log\|e^{-\beta K_R}e^{s_0 S_N(P)}e^{-\beta K_R}\|$。由定义，按闭型有 $e^{s_0 S_N(P)}\le e^{B+2\beta K_R}$。取算子单调的对数即得 $s_0 S_N(P)\le B+2\beta K_R$。具体地，对 $u>0$，预解式按反向序，因预解式二次型可由原正型作变分。沿 $u$ 积分 $(1+u)^{-1}I-(A+u)^{-1}$ 即得 $\log A$ 的型序，两边原算子都不小于一，故也适用于无界右端。取平均及各级上极限就得 (4)。

## 先扩阵列的实现

若对任意大的固定盒 $C$ 有 (2)，可以在[构造压强切线态](../dopant/state.md#选剂量与近基态)时选择 $W_R$，使所选 $\sigma_R$ 满足[稀有事件](rare.md#内区的一个条件)。条件也可仅检验各盒中内部旋转不变的投影。具体地，对位置平均的每一分支，
$$
         \sigma_R(A)=
         \int W_R^{-2}\eta(y/W_R)
                       \rho_R(\alpha_{0,y} A)\,d^2 y ,
                   \qquad \rho_R(K_R)\le C_0 W_R^2 ,
$$
$\eta$ 为固定非负光滑紧支概率密度。先考虑一枚投影 $A=P$。把支撑放在边长 $O(W_R)$ 的方形内。对每一网格偏移 $z\in[0,d)^2$，选择 $d$ 格距边长 $N=\lceil c W_R\rceil$ 的方阵覆盖所有非零权的格点，$c$ 足够大。因原表可移至平移后的态上，能量不变，有
$$
 \sigma_R(P)\le C_{\eta,d,c}
      \sup_{\rho(K_R)\le EN^2} N^{-2}\rho(S_N(P)).
$$
这里整数平移部分和连续偏移都可吸收，常数 $E$ 固定。对 $z$ 积分即得上式。若 $\sigma_R$ 内部旋转不变，则任意正收缩可先作内部平均，保持真空概率及该态的概率，再以[真空小概率投影](rare.md#内区的一个条件)代替。因而只检中性投影足够，两端混合亦然。

在 (2) 取可数个耗尽盒、正整数 $E$、$\delta=1/n$。每个 $R$ 选择 $W_R$ 足够大，使前有限多项都达到各自 $N$ 上极限加趋零误差的上界，并同时满足所引切线构造的剂量、谱带及固定测试逼近。有限表随 $R$ 增加即可。若 $W_R$ 预先指定，须直接检验相应对角阵列，单凭 (2) 的次序不能替换。

## 完全等价的一次真空读数

若只求 (2)，则有更弱的等价真空检验，留白随阵列缩短。取
$$
       T_{R,N}(P)=e^{-K_R/N^2}
              \big(\exp(S_N(P)/N^2)-I\big)e^{-K_R/N^2}.
$$
在同一全荷空间固定一份忠实正规态 $\tau_R$，可取一组真空局部制备的凸混合，及一份任意小的实时间开集作为整组的共同支撑。确实由[全荷循环性](../lattice/wedgeall.md#结论)，从该开集代数选可数个收缩 $B_i$ 使 $B_i\Omega_R$ 张成稠密。按正可和权取
$\sum_i w_i\omega_R(B_i^*(\cdot)B_i)$ 再归一即可。于是 (2) 等价于
$$
       \lim_{\delta\downarrow0}\limsup_R\limsup_{N\to\infty}
        \sup_{\omega_R(P)\le\delta}
                 \lim_{m\to\infty}\tau_R(T_{R,N}(P)^m)^{1/m}=0 .    \tag{3}
$$
这里同一个固定测试在每个位置、每一步重复，$m$ 的极限先于阵列扩大。端部允许为固定 $R$ 选择上述共同制备，与 $N,m,P$ 无关。

的确，由正性、谱定理和忠实性，最内极限为 $\|T_{R,N}(P)\|$。又 $\exp(S_N/N^2)-I$ 在正序中夹在 $S_N/N^2$ 与 $(e-1)S_N/N^2$ 之间。故也可改为每次从阵列中均匀平均一枚投影。将 $S_N/N^2$ 的两端乘 $e^{-K_R/N^2}$ 后，在 $P_L^R$ 内撤去两端代价至多 $e^{2L}$，结合 (2) 证明中的尾估计即由 (3) 推出 (2)。反向，先只取 $P_L^R$ 内单位向量，用 (2) 的 $E=L$，带外热因子的算子范数至多 $e^{-L}$。两端截断总误差至多 $2(e-1)e^{-L}$，最后送 $L\to\infty$ 即得 (3)。

以上前两节只用局部交换、正能量和谱测量，(3) 另用全荷循环性。检验仍需控制越来越长的测量表，未从固定点数的红外真空匹配推出。

## 固定剂量保留正重的正规部分

按[先扩阵列](#先扩阵列的实现)的平均方式，令 $\operatorname{supp}\eta$ 包含在边长严格小于 $a$ 的方形内。对每个固定盒及其格距 $d$，可取 $N=\lceil aW_R/d\rceil$。若 $C_0$ 是平均前的共同面积能量界，[残重](fraction.md#先看固定盒内的稀有事件)在该盒至多
$$
        \|\eta\|_\infty \,a^2
          \frac{2\beta C_0 d^2/a^2+D(\beta,s_0)}{s_0}.
$$
这是 (4) 以 $E=C_0 d^2/a^2$ 使用，网格平均的因子为 $\|\eta\|_\infty N^2d^2/W_R^2$。正收缩可按前述做法以投影代替。若取凸混合，则对各分支按同一共同上界处理。

因此只要对任意大的固定盒，能以同一剂量 $s_0>0$ 和同一 $b_0>0$ 取得
$$
         D(b_0/d^2,s_0)=0,\qquad
                     2 b_0 C_0\|\eta\|_\infty<s_0,
$$
就有 $q<1$。此处的 $\beta$ 按**格网间距**的平方倒数取，与整张阵列的大小无关。由[不变的正规分量](fraction.md#不变的正规分量)可在其余前提下保留一份磁网化学势基态。其密度等于原切线斜率仍可用该页单窗检验。
