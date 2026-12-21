# 独立于孔集的随机改图与局部行和

**研究推导，待复核。** 用[泡图下界](power.md)的三维临界 XY、尺度 $L,b,P,R,K$、选中的段和指标 $I_{J_j}$，以及该页 (5) 和 (7) 之间定义的稀疏核 $\mathcal J$。本页允许有限图边强 $0\le J\le\beta_\chi$ 本身为随机量。记 $F^p$ 为此图再作半径削弱后的带腿核，$F^1$ 为其初值。固定格点集 $S\subset Q_{KR}$，随机改图独立于 $S$。给定 $S$ 后的自由盒、初始图随机性与下文的条件期望均按此约定使用。

## 结论

取与 $S$ 独立的非负源 $w$，允许它依赖初始图及其抽样资料，支于 $Q_{(K+2)R}$。假设对任意距 $S$ 至多 $2^{L/64}$ 的 $x$ 有
$$
    \Big\|(F^1w)_x\Big\|_{L^4(J)}\le C_K\sqrt{A_R},\qquad
                   w_x\le C_K \sqrt{A_R}\,2^{-L/8}\quad\text{几乎处处} .                \tag{1}
$$
改图随机性不需平移不变。取
$$
          N=A_R |S|,\qquad Z=A_R\sum_{x,y\in S} A_{1\vee |x-y|}.
$$
对每个固定 $c_1>0$，若 $N+Z\le L^{c_1}$，则
$$
 \boxed{\quad
    \mathbb E_J\Pi^1_{ww}(\gamma\cap S\ne\varnothing)
          \lesssim_{K,c_1}
            (A_R C_{\mathcal J}(S)+L^{-10})\,b^3 .
 \quad}                                                            \tag{2}
$$
这里 $\Pi^1$ 是受当前 $J$ 支配的普通单副本开迹。也可对固定 $L$ 在自由盒穷竭的上极限中使用 (1)–(2)，因为 (1) 只涉及有限位置且可把其常数放大一次。

## 一个格胞共用的短壳

对终态半径 $p$ 置 $m_i=(F^p w)_i$。固定所选尺度 $s=8\cdot 2^i$，$i\in I_{J_j}$，置 $\Lambda_s=C_K(1+\sqrt{D_s}E_{J_j}^{3/2})$。按边长 $s/64$ 的整数格胞分组。对每个与 $S$ 相交的胞 $B$，存在只依赖初始图及其源的非负系数 $c_{Bz}$，支于 $B+Q_s$，满足
$$
 \begin{aligned}
        m_x&\le\frac{\Lambda_s}{X_s}
                     \sum_{z:\,|z-x|\le s} F^p_{xz} c_{Bz}
                   &&(x\in S\cap B),\\
          \sup_z \|c_{Bz}\|_{L^4(J)}
              &\lesssim_K \sqrt{A_R}.
 \end{aligned}                                                       \tag{3}
$$
第一行对所有半径同时成立。这个共同系数使以后可在一个格胞内对起点求和，第二行只要求逐点的四阶矩界。

具体地，在胞中固定中心 $a$，取 $l=s/8$，沿[局部振幅证明](row.md)的移动平面从 $w$ 向 $B$ 读。先取距 $a$ 大于 $32l$ 的源。每一面切在离 $a$ 至少 $l$ 处，故对所有 $x\in B$ 均必有首停。切开入边后保留末段 $F^p_{xz}$，$z$ 与 $a$ 距离在 $[l,4l]$ 内，余下系数对 $x$ 相同。首段删去 $p$ 的削弱，**保留**初始图 $J$。下面说明这个系数作完移动平均后，$L^4(J)$ 范数至多
$$
                          C_K E_{J_j}^{3/2} l^{-3/2}\sqrt{A_R}.
                                                                    \tag{4}
$$

在[局部平面 (3)](row.md#一块局部平面)的证明里，把长腿目标换成上面取出的源，在第一次局部停止的尾段用 $(F^1 w)_u$ 上界。初始失败和不要求浅层增益的分支也用同一上界。这里 $u$ 与 $B$ 相距 $O(s)$，所以 (1) 适用。在所有这些项里，此前短段的初始图 $J$ 都按 Ginibre 放大到全临界图，保留必要的局部辅助折叠参数即可，故给各 $(F^1 w)_u$ 的系数非负且不再依赖 $J$。追加一次局部停止时只在短段中操作，长腿的这个处理不变。局部辅助折叠与 $J$ 独立。因此可用 Minkowski 把长腿位置逐项换成 $C_K\sqrt{A_R}$。这正是该页 (3) 中 $B$ 常数的用法。最后对六面位置和致停编号平均，照[移动面求和](row.md#移动面取平均)得 (4)。所有短段去掉 $p$ 及所用 $J$ 的削弱以后，上界不依赖 $p$，故可取同一组系数。

对距 $a$ 介于 $4l$ 与 $32l$ 的源，同样用 $l/8$ 及同一中心，外点仍未及 $B$。半径至少为 $l/8$，大于胞的半径。振幅上界只增加固定倍数。更近的源直接用 (1) 第二项，其系数也满足 (4)，因 $s\le 8\cdot 2^{L/2048}$。这些项均有 $|z-x|\le s$。将系数乘上 $X_s/\Lambda_s$ 即得 (3)。

## 对偶的确定性电荷

对 $\mu\ge0$ 支于 $S$，记
$$
    \nu_x=\mu_x m_x/\sqrt{A_R},\qquad
    H=\mu^{\mathsf T} F^p\mu,\qquad
    H_*=\sum_{x,y}\mu_x\mu_y A_{1\vee|x-y|}.
$$
每胞取
$$
       V_B=1+\frac{1}{s^3 A_R}\sum_{z\in B+Q_s} c_{Bz}^2 ,
                   \qquad \|V_B\|_{L^2(J)}\lesssim_K 1 .
$$
把 (3) 乘 $\mu_x$ 先在 $B$ 内求和，再对 $z$ 用 Cauchy–Schwarz，有
$$
       \frac{A_s}{\Lambda_s^2}\frac{\nu(B)^2}{V_B}
           \le \frac1{X_s}\sum_{z}
                     \left(\sum_{x\in B:\,|x-z|\le s}
                                        \mu_x F^p_{xz}\right)^2.
$$
令 $k_s=1/(X_{2^i} E_{J_j}^3)$，所以由[稀疏权比较 (5)](power.md#只查选中的行和)，$k_s\lesssim (1-X_s/X_{2s})A_s/\Lambda_s^2$。再加 $s=1$ 的单点胞，取 $k_1=1$，$V_{\{x\}}=1+(F^1w)_x^2/A_R$。此项用 $m_x\lesssim q_x(F^1w)_x$ 及 $F^p_{xx}=q_x$，由[逐点估计](erase.md#收尾)即得相同的二次上界，允许固定常数。对所有胞及所取尺度求和，由[双副本壳二次和 (4)](shell.md#所有壳的二次和)得
$$
       \sum_s k_s\sum_B\frac{\nu(B)^2}{V_B}
              \lesssim_K H\big(1+\log_+(H_*/H)\big)^2 .             \tag{5}
$$

固定 $S$ 非空时取核 $\mathcal J$ 的均衡测度 $\lambda$，支于 $S$，总质量为 $C_{\mathcal J}(S)$。极小点向每个点作单侧变分给 $\mathcal J\lambda\ge1$ 于 $S$，正支撑取等。把与 $B$ 最小距离至多 $s$ 的胞的并记作 $B^+$。有
$$
    \begin{aligned}
          \nu(S)&\le\nu^{\mathsf T}\mathcal J\lambda
                  \le\sum_s k_s\sum_B\nu(B)\lambda(B^+),\\
          W_J&=\sum_s k_s\sum_B V_B\,\lambda(B^+)^2,\qquad
          \|W_J\|_{L^2(J)}\lesssim_K C_{\mathcal J}(S).
    \end{aligned}
$$
各和只取与 $S$ 相交的胞。最后一步用每胞邻胞数有统一上界，故 $\sum_B\lambda(B^+)^2\lesssim\sum_B\lambda(B)^2$，同一胞两点距离不超过 $s$，再按 $s$ 求和至多为常数乘 $\lambda^{\mathsf T}\mathcal J\lambda$。关键是 $\lambda$ 在初始图抽样以前已经固定。由 (5) 与 Cauchy–Schwarz 得
$$
             (\mu^{\mathsf T}F^p w)^2
              \lesssim_K A_R W_J H\big(1+\log_+(H_*/H)\big)^2 .
                                                                    \tag{6}
$$

## 只对已给定初始图用一次确定性命中界

定义 $m_x^0=(F^1w)_x$，$M_0=\sum_{S}(m_x^0)^2$，$Z_0=\sum_{x,y\in S}m_x^0 m_y^0 A_{1\vee|x-y|}$。有 $\mathbb E_J(M_0+Z_0)\lesssim_K N+Z$。改图上取 $\mu=\mathbf1_S m$，则 $H_*\le Z_0$。由 $m_i\lesssim q_i m_i^0$ 和 Cauchy–Schwarz，
$$
      M^2=\left(\sum_{i\in S}m_i^2\right)^2
            \lesssim\sum_{i\in S} q_i m_i^2
                           \sum_{i\in S} (m_i^0)^2\le H M_0 .
$$
若 $M\ge L^{-c_1-30}$，则 (6) 给
$$
      M^2\lesssim_{K,c_1} A_R W_J H
             \left(b+\log(1+M_0+Z_0)\right)^2.
$$
应用[分档末式 (5)](erase.md#改图只需检查一项非负读数)，可得条件硬命中至多为
$$
 C_{K,c_1}(A_R W_J+L^{-12})
                  (b+\log(1+M_0+Z_0))^3+C_K\sqrt{M_0 L^{-c_1-30}}.
                                                                    \tag{7}
$$
由 $\mathbb E_J(M_0+Z_0)\lesssim_K L^{c_1}$ 和 Markov 积分，$\log(1+M_0+Z_0)$ 的六阶范数为 $O_{K,c_1}(b)$。上文 $W_J$ 的二阶范数界正好可以对 (7) 第一项用 Cauchy–Schwarz。末项直接用 Jensen。由此得到 (2)。
