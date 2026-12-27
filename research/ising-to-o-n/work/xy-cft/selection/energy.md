# 径向能量给出局部相对熵及条件信息的上界

**研究推导，待复核。** 在三维最近邻自由 XY 的任一伸缩不动磁聚点上工作。用完整物理径向能量 $D_{\rm p}$ 和真空 $\Omega$。取任一单位盘内的局部代数 $M$，或[横截口的几何](../membrane/pinch.md#结论)，有界的三片 $D,A,B$ 合并在单位盘的固定紧内，横截宽度 $0<w<1$。允许按原文的条件先在给定片中留缝。以 $\delta$ 表 $I(A:B\mid D)$。对正迹类算子 $\rho$，写
$$
  R_M(\rho)=p\,D\big((\rho/p)|_M\Vert \omega|_M\big),\qquad
         \delta(\rho)=p\,\delta(\rho/p),\qquad p=\operatorname{Tr}\rho ,
$$
$D(\cdot\Vert\cdot)$ 是相对熵，$\omega$ 是真空态，零分支取零。略记 $\rho=|\xi\rangle\langle\xi|$ 时的值为 $R_M(\xi),\delta(\xi)$。

## 结论

记 $P_L=\mathbf1_{[0,L]}(D_{\rm p})$。对 $P_L\xi=\xi$ 有
$$
 \boxed{\qquad
           R_M(\xi)\le C(1+L)^3\|\xi\|^2,\qquad
           \delta(\xi)\le Cw^{-2}(1+L)^6\|\xi\|^2 .
       \qquad}                                                      \tag{1}
$$
更一般地，任意 $\eta>0$ 有
$$
 \boxed{\begin{aligned}
    R_M(\rho)&\le C_\eta \operatorname{Tr}[\rho(1+D_{\rm p})^{3+\eta}],\\
    \delta(\rho)&\le C_\eta w^{-2}
                              \operatorname{Tr}[\rho(1+D_{\rm p})^{6+\eta}].
 \end{aligned}}                                                     \tag{2}
$$
这里与下文的非负算子能量迹以正形式读。$R_M$ 一式不要求横截口。取外包盘为任一固定盘时先移动和伸缩使其成为单位盘，可直接以该盘的径向能量读 (1)、(2)。不用假定真空在正离的两端上由其**自身边缘**之积的有界倍数支配。

## 带标号的两次混合

令 $\sigma_i\ge0$，$\sigma=\sum_i\sigma_i$ 迹有限，记 $p_i=\operatorname{Tr}\sigma_i$、$p=\operatorname{Tr}\sigma$，并设 $S=\sum_i p_i\log(p/p_i)<\infty$，零项略去。对 $J=R_M$ 或 $J=\delta$ 都有
$$
                       J(\sigma)\le \sum_i J(\sigma_i)+S .           \tag{3}
$$
另若 $0\le \rho\le\sigma$，则
$$
                       J(\rho)\le J(\sigma)+p\log2 .                \tag{4}
$$
相对熵在 (3) 不用 $S$。确实固定有限矩阵输出后，归一化分解引起的相对熵减量为读出标号的互信息再乘 $p$，至多 $S$。在 (4) 只作 $\rho,\sigma-\rho$ 两项分解。若 $M$ 取整个单位盘，可取[内部有限矩阵逼近](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)，由[相对熵二次式](../action/information.md#相对熵二次式)得相对熵为有限输出相对熵的上确界。对任意子代数，(1)、(2) 用整个单位盘上的结论再限制即可，故以下只需相对熵的整盘版本。

对于 $\delta$，先固定两测量端的任意有限输出 $X,Y$，再把条件端用有限输出 $Z$ 逼近。归一化混合前后条件信息的差等于
$$
               I(X:J_0\mid Z)-I(X:J_0\mid ZY),
$$
其中 $J_0$ 是经典标号，右侧写为混合后减混合前平均。两项均介于零和标号熵之间。给定 $X,Y$，按[一边读数的互信息 (5)](../fixed/matrix.md#一边读数的互信息)用同一列 $Z$ 使两项普通信息在每份态上都恢复，得到以真实 $D$ 给定时的同一结论。可数混合中只须依次加密前有限个输入，因 $X$ 的阶数固定，余下尾项由 $2p_i\log\dim X$ 上盖。这里 $\dim X$ 指矩阵阶数。对 (3) 在混合后取 $X,Y$ 的上确界，对 (4) 在所要的子态上取上确界，都用[双侧有限测量的定义](../fixed/matrix.md#定义与结论)及非负性即可。

于是若 $\xi=\sum_i \xi_i$ 在范数中收敛，$q_i>0$，$\sum_i q_i\le1$，可取
$$
                \rho=|\xi\rangle\langle\xi|,\qquad
               \sigma_i=q_i^{-1}|\xi_i\rangle\langle\xi_i|.
$$
由 Cauchy 不等式 $\rho\le\sigma$，所以 (3)、(4) 给
$$
         J(\xi)\le
                \sum_i q_i^{-1}J(\xi_i)+S+p\log2.                  \tag{5}
$$
各上界均只在相应右端有限时使用。可用任意正的参考概率 $a_i$ 给出 $S\le\sum_i p_i\log(1/a_i)$。

## 在整盘的外部制备

先设 $\|\xi\|=1$，$P_L\xi=\xi$。令 $k_0=\lceil 2(1+L)\rceil$。由[盘外制备 (1)](../membrane/cycle.md#连同高带误差一起估计)，每个整数 $k\ge k_0$ 有盘外算子 $Y_k$ 满足
$$
             \|Y_k\|\le e^{C k^3},\qquad
                    \|\xi-Y_k\Omega\|\le e^{-k^2}.
$$
首项取 $Z_0=Y_{k_0}$，第 $j\ge1$ 项取 $Z_j=Y_{k_0+j}-Y_{k_0+j-1}$。于是 $\xi=\sum_j Z_j\Omega$。置 $u_j=\|Z_j\Omega\|^2$。有 $u_0\le4$，$u_j\le4 e^{-2(k_0+j-1)^2}$ 对 $j\ge1$ 成立。因为 $Z_j$ 同全盘对易，在盘上相应非归一化态至多为 $\|Z_j\|^2\omega$，故相对熵至多付
$u_j\log(\|Z_j\|^2/u_j)$。以[收窄切口的分支上盖 (1)](../membrane/pinch.md#结论)计条件信息，得
$$
 \begin{aligned}
     R_M(Z_j\Omega)&\le C u_j[(k_0+j)^3+\log_+(1/u_j)],\\
     \delta(Z_j\Omega)&\le C w^{-2}u_j[(k_0+j)^6+\log_+^2(1/u_j)] .
 \end{aligned}
$$
取 $q_j=a_j=2^{-j-1}$。因 $u\log_+^2(1/u)\le C\sqrt u$，(5) 的上述级数最多分别付 $C k_0^3,Cw^{-2}k_0^6$，包括标号熵和 $\sigma$ 的迹。得到 (1)。

## 高能尾与混合态

对纯向量以 $1+D_{\rm p}$ 的谱区间 $[2^j,2^{j+1})$ 作正交分解，$j\ge0$。在 (5) 中取 $q_j=a_j=(1-2^{-\eta})2^{-\eta j}$。由 (1)，对第 $j$ 项除向量范数平方外，相对熵至多付 $C2^{3j}$，条件信息至多付 $C w^{-2}2^{6j}$。加上标号费 $O_\eta(j+1)$ 再除以 $q_j$ 即得 (2)。

对一般 $\rho$，取谱分解，按 (3) 相加即可。所需标号费等于 $\operatorname{Tr}\rho$ 乘归一后的谱熵。由[全部物理荷的径向热迹 (1)](../copy/purity.md#结论)，它至多为
$$
       \operatorname{Tr}(\rho D_{\rm p})+
                \operatorname{Tr}\rho\,\log\operatorname{Tr}e^{-D_{\rm p}} .
$$
这也可对本征向量 $v_j$ 选参考概率正比于
$\exp(-\langle v_j,D_{\rm p}v_j\rangle)$，用凸性和正交性直接估计。给出 (2) 所需的统一上界。

## 同一真实二次型

取[检测在有界能态上的统一精度](../cofinal/uniform.md)，记输出的条件信息和四份边缘相对熵组成的有号二次型为 $L_n$，真空中心化的一阶向量为 $G_n$。由 (2) 与[真实二次型的恢复 (4)](../cofinal/uniform.md#返回条件信息的二次型)，在 $s>3$ 时对任意
$\xi,\zeta\in\mathcal H_s=\operatorname{Dom}(1+D_{\rm p})^s$
有
$$
 \begin{aligned}
        L_n(\xi,\zeta)&\longrightarrow L(\xi,\zeta),\\
      \sup_n |L_n(\xi,\zeta)|&\le C_s w^{-2}
                        \|\xi\|_{\mathcal H_s}\|\zeta\|_{\mathcal H_s},\\
        L[\xi]&=\delta(\xi)+R_{DA}(\xi)+R_{DB}(\xi)-R_D(\xi)-R_{DAB}(\xi).
 \end{aligned}                                                       \tag{6}
$$
图范数取 $\|\xi\|_{\mathcal H_s}=\|(1+D_{\rm p})^s\xi\|$。第二式先在同一向量上用数据处理与条件信息的逐级上界，再极化，所用 $\epsilon_n\le1$。对每个 $s>3$ 还有
$$
            \|(1+D_{\rm p})^{-s}(G_n-G)\|\longrightarrow0 ,
                     \quad \langle G,\zeta\rangle
                   =L(\Omega,\zeta)-\delta(\Omega)\langle\Omega,\zeta\rangle .
                                                                    \tag{7}
$$
这里 $G$ 是连续泛函所对应的负阶向量。先在任意低带用 (6) 及维数有限，再用 $3<s'<s$ 的上界将能量 $N$ 以上的尾压至 $O(N^{s'-s})$ 即可。这还保证 (6) 在 $\mathcal H_s$ 的单位球积上一致。结论只需检测的有界能精度，未另加对全部外部收缩的精度要求。

## 分离代价同能量相加

由[分片费与标号对数相加 (8)](../membrane/pinch.md#让分片数与概率对数相加)，上面 (1)、(2) 第二行可加强为
$$
 \begin{aligned}
             \delta(\xi)&\le C [w^{-2}+(1+L)^3]\|\xi\|^2
                                   &&(P_L\xi=\xi),\\
             \delta(\rho)&\le C_\eta \operatorname{Tr}
                    \rho[\,w^{-2}+(1+D_{\rm p})^{3+\eta}\,] .
 \end{aligned}                                                       \tag{8}
$$
确实盘外制备中的 $\delta(Z_j\Omega)$ 改为
$$
             C u_j [w^{-2}+(k_0+j)^3+\log_+(1/u_j)] .
$$
用原权重得低带上盖。对一般向量先在 $1+D_{\rm p}\le W=\max(2,w^{-2/3})$ 取整段，其上以 $W2^j$ 到 $W2^{j+1}$ 作正交分解。首段取 (5) 中 $q=a=1/2$，余段按 $2^{-\eta j}$ 分配另一半。在高段 $w^{-2}\le (W2^j)^3$，所以只需用能量支付这些段及标号费用。这就给出第二式，混合谱熵同前。相应地 (6)、(7) 对每个 $s>3/2$ 成立。

对[把支撑放在测量端的分支估计 (6)](lift.md#分支只依赖对易子)，将变宽切缝的式 (3) 换成同一新界的 (7)，各处放置、测量、单向传递都在原位置进行。故在那里还可分别用
$$
 \begin{aligned}
     B_v&\le C_\eta\operatorname{Tr}\sigma
                       [\,w^{-2}+(1+D_{\rm p})^{3+\eta}\,],\\
     B_v&\le C [w^{-2}+\omega(Q\log_+ Q)] .
 \end{aligned}
$$
首式仍用物理谱分解的标号，第二式用 $q_k$ 的一次对数，标号熵按 $O(1+k)$ 计即可。
