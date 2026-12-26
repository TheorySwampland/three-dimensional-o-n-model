# 两个未钉端分别停下后的总变差

**条件推导，待复核。** 结合[双端未钉比较](../kelvin/paired-end.md)与[一枚活跃号的停时](stop.md)。两端的 FK 记录都在唯一活跃号或没有活跃号时停下。因此接入[一阶体积估计](contact.md)时，只在两个真实核上各付一次换端剂量，不再要求预先给出所有穿越簇的体积下尾。

## 设置

假设 W、H 与[正场换端输入](positive.md#余图)。在三维最近邻 $\beta_\chi$ 有限自由原格图上，取两只不交的完整盒 $Q_{b_i s_i}(o_i)$，$i=1,2$。取 $b_i$ 充分大，内端 $J_i=Q_{s_i}(o_i)$，接收窗 $I_i=Q_{10s_i}(o_i)\cap(2\mathbb Z)^3$。用第一色 $Y_x=r_x\sigma_x$，令

$$
        A_i=\sigma_{J_i},\qquad
        Z_i=v_{s_i}^{-1}\sum_{x\in I_i}Y_x .
$$

先给全部振幅，另在两只大盒的共同外部取真实第一色报告，记合并资料为 $\mathcal H$。报告可依次选择位置，给定原格后只用该区的振幅、已读答案、所选点的号和独立噪声。各点的条件作用仍为单点似然。设

$$
        D(U,V\mid\mathcal B)
          = E\|\mathcal L(U,V\mid\mathcal B)
                  -\mathcal L(U\mid\mathcal B)\otimes\mathcal L(V\mid\mathcal B)
                                                   \|_1
$$

用总变差质量。则有 $\gamma>1/2$，对任意 $1<d<2\gamma$，

$$
 \boxed{\quad
 D(A_1,A_2\mid\mathcal H)
   \le C_d L(s_1)L(s_2)
       \left( E\operatorname{Cov}(Z_1,Z_2\mid\mathcal H)
                    + b_1^{-d}+b_2^{-d}\right).
       \quad}                                                       \tag{1}
$$

左侧可把两组各自的停止记录也包括进对应端内。由[中间正场估计](../arm/nearly.md)可用 $L(s)=(\log(2+s))^{2+\eta}$，任意固定 $\eta>0$。若有固定剂量输入则可用 $L=1$。这里不先给两只盒中的任何端号。

## 读入两份停止记录

分别围绕两盒按[倍增停止](stop.md#升到合适的外沿)令 $\Pi_i$ 为第一色 FK 内开闭的停止记录。记

$$
    \mathcal F_0=\mathcal H,\qquad
    \mathcal F_1=(\mathcal H,\Pi_1),\qquad
    \mathcal F_2=(\mathcal H,\Pi_1,\Pi_2).
$$

按[整表版本](stop.md#保留整个外号分布)，任意 $d<d'<2\gamma$ 有

$$
 \begin{aligned}
      D(\Pi_1,(A_2,\Pi_2)\mid\mathcal F_0)&\le C b_1^{-d'},\\
      D(A_1,\Pi_2\mid\mathcal F_1)&\le C b_2^{-d'} .
 \end{aligned}                                                       \tag{2}
$$

第一行的外部变量可以从真实外号和独立种子取出。第二行把 $\Pi_1$ 作为外部附加记录，能从第一端全部预定大盒内边中读出。对联合条件分布先提取第一组停止记录，对余项再提取第二组停止记录，用全概率和三角不等式得

$$
      D((A_1,\Pi_1),(A_2,\Pi_2)\mid\mathcal H)
         \le C(b_1^{-d'}+b_2^{-d'})+ D(A_1,A_2\mid\mathcal F_2).
     \tag{3}
$$

同时有

$$
       E\operatorname{Cov}(Z_1,Z_2\mid\mathcal F_2)
           \le E\operatorname{Cov}(Z_1,Z_2\mid\mathcal H)
                        + C(b_1^{-d}+b_2^{-d}).
     \tag{4}
$$

对加入 $\Pi_i$ 的一步，记 $j\ne i$。两份预报 $Z_j$ 的条件分布相差的总变差质量记作 $e$，则 $0\le e\le2$ 且 $Ee\le C b_i^{-d'}$。这里对 $Z_j$ 使用整个 $I_j$ 的远端号表比较。由 Hölder，预测均值的绝对差至多为

$$
   e^{1-1/k}\big(
        E[|Z_j|^k\mid\mathcal F_i]+E[|Z_j|^k\mid\mathcal F_{i-1}]
                              \big)^{1/k}.
$$

真实律下 $Z_i,Z_j$ 的所有固定阶矩有一致界。乘 $|Z_i|$ 取平均再用 Hölder，代价至多为 $C_k b_i^{-d'(1-2/k)}$。取 $k$ 充分大，对两个全协方差分解求和得 (4)。

## 两端各自只有一枚活跃号

取两端均成功且各有一枚从所选固定内盒外邻层穿至停止外沿的截断分量的情形。分量分别为 $C_1,C_2$。各固定内盒为 $U_i=Q_{a s_i}(o_i)$，$a$ 为[停时](stop.md#升到合适的外沿)中的常数。把 $U_i$ 和所有相接边放回本端停止盒时，$C_i$ 扩成 $C_i^+$。记

$$
  H_i=\{C_i^+\cap J_i\ne\varnothing\},\qquad
  M_i=\frac1{v_{s_i}}\sum_{x\in I_i\cap C_i^+}r_x,\qquad
  c=\operatorname{Cov}(\eta_1,\eta_2\mid\mathcal F_2)
$$

其中 $\eta_i$ 为 $C_i^+$ 的号。其余情形置 $c=0$。

条件于 $\mathcal F_2$，两端除各自的 $\eta_i$ 以外，所有碰 $I_i$ 的分量号都是独立的公平号。铁磁性给 $c\ge0$。对两枚号的联合律，其与边缘积的总变差质量恰为协方差绝对值。因此有

$$
 \begin{aligned}
   D(A_1,A_2\mid\mathcal F_2)
     &\le E[c\mathbf1_{H_1}\mathbf1_{H_2}]
                       +C(b_1^{-2\gamma}+b_2^{-2\gamma}),\\
   E[c M_1M_2]&\le E\operatorname{Cov}(Z_1,Z_2\mid\mathcal F_2).
 \end{aligned}                                                       \tag{5}
$$

第一行例外是任一停止失败，无跨越时该端没有信息。第二行在两端都有一分量时逐份等号，余下记录用协方差非负。

分别固定两个停止半径。在各自只有一枚分量的这些记录上，给出全部振幅与停止内开闭，先对真实报告平均 $c$。所得 $\bar c$ 只依赖停止盒外沿及外部的振幅，以及由不进入 $U_i$ 的开闭给定的外沿合并和两枚分量在外沿的位置。理由同[单端 (6)–(8)](stop.md#真实磁窗)。未读的全图开闭不影响各 $H_i,M_i$ 的计算，因为从本端外面进入 $U_i$ 一定见到 $C_i$。据此对第一端用 $\bar c\mathbf1_{H_2}$ 作为外记录的权，将 $\mathbf1_{H_1}$ 上盖为 $C L(s_1)M_1$ 的期望，再对第二端用 $\bar c M_1$ 作为外记录的权。两个步骤都包括这两个半径的停止和唯一分量指示。于是合并半径、恢复报告后

$$
      E[c\mathbf1_{H_1}\mathbf1_{H_2}]
                    \le C L(s_1)L(s_2) E[c M_1M_2] .
$$

与 (3)–(5) 合并即得 (1)。这里并未把给定振幅后的两份独立样本各自的振幅当作独立，也没有把观察到的符号报告从盒外移到盒内。
