# 任意整数磁通窗的总变差与连续余项的倾斜

研究推导，待复核。沿用[高斯卷积面权](convolution.md)的 $W,I,Y,X,\widehat I,\widehat Y$ 约定，其中 $\widehat Y=X-\widehat I$。本页把固定阶混合矩推进到一整个有限窗内的任意有界观测，允许边数随格距增长。只用原格小场估计，不假设周期方差条件、流的标度紧性或多标记树界。

## 结论

固定 $\sum_x|q_x|\le d$，取任意有限对偶边集 $E$ 和 $|f|\le1$ 的复函数 $f:\mathbb Z^E\to\mathbb C$。对实边表 $B$，记
$$
   \chi_Y(B)=[0;e^{i\langle B,Y\rangle}]_W,\qquad
   \Delta_q(f,B)= [q; f(I|_E)e^{i\langle B,Y\rangle}]_W
                         -[q;f(n|_E)]_{\rm XY}\,\chi_Y(B).
$$
两份权都按各自真空归一。格点电荷满足 $c=g^2/(4\pi^2)\downarrow0$，$\beta$ 在 $[\beta_0,\beta_\chi]$ 中任意变化，$\beta_0>0$。每个 $c$ 先沿偶环面送边长 $L\to\infty$。令 $b_0=1/792$。

**无连续余项源。** 有
$$
     \limsup_{L\to\infty}\sup_{|f|\le1}|\Delta_q(f,0)|
            \le C_d(1+|E|)e^{-2b_0/c}.                              \tag{1}
$$
这包括 $q=0$ 的概率总变差。位置可随环面任选，不用把所有边包在小盒里。

**一般实源。** $E$ 和 $B$ 的支撑各为有限集，取其在大环面的自然嵌入。若
$$
     \log(2+|E|+|\operatorname{supp}B|+\|B\|_1)=o(c^{-1}),\qquad
                        c^2\|B\|_2^2=o(1),                           \tag{2}
$$
则存在 $b>0$，对充分小 $c$ 有
$$
     \limsup_{L\to\infty}\sup_{|f|\le1}|\Delta_q(f,B)|\le C_d e^{-b/c}.
                                                                    \tag{3}
$$
上式中 $I,Y$ 可同时换成 $\widehat I,\widehat Y$，分母也可替换。更确切地 $\chi_Y(B)\ge e^{-c\|B\|_2^2/2}$，故在 (2) 下除以任一分母后仍有指数精度。式 (1) 的舍入版本也成立。

## 删边与齐向小场

在同一环面上任意降低部分自旋边强度，$0\le J_e\le\beta$。$Z_{J,t}$ 表示普通 XY 加齐向场 $t\ge0$ 的配分，$C_{J,t}(p)$ 为相应角角色矩。另记
$$
 Z^K_{J,B}=\int e^{\sum J_e\cos(D\theta)_e} K(D\theta+B)\,d\theta,
    \qquad C^K_{J,B}(p)=
     \frac{\int e^{ip\cdot\theta+\sum J_e\cos(D\theta)_e}
                         K(D\theta+B)\,d\theta}{Z^K_{J,B}},
$$
$K$ 是[精确表示 (4)](convolution.md#精确分解)，其余参数不随 $J$ 改动。令 $h=16e^{-1/(24c)}$，$M=M_L(h)$ 是**未删边**的 $\beta$ 环面上的齐向磁化。所有降耦图上的正场磁化均不超过 $M$，因把场接到同一外点可用 Ginibre 单调性。故[角角色夹逼及集中](convolution.md#角角色的夹逼)逐字用于每个 $J$，特别有
$$
 \begin{aligned}
      C_{J,0}(p)&\le C^K_{J,0}(p)\le C_{J,h}(p),\
      C_{J,h}(p)-C_{J,0}(p)&\le C_d M^2
                 &&(\textstyle\sum p_x=0,\ \sum|p_x|\le d),\
      \|\mu_{k,J}(e^{ip\cdot\theta})-C_{J,0}(p)\|_{L^2(\pi_J)}
                                  &\le C_d M
                 &&(\textstyle\sum|p_x|\le d).
 \end{aligned}                                                      \tag{4}
$$
第一行对任意高荷、重复点、断开的图都成立，没有常数。$\mu_{k,J}$、$\pi_J$ 指按整数梯度商条件化后的角律和商上的边缘。

设 $J=\beta$，删去 $E$ 中全部自旋相互作用后的表记 $J^-$，保持 $K$ 不变。对每个 $l\in\mathbb Z^E$ 在 $E$ 外补零，$w_l=\prod_{e\in E}I_{l_e}(\beta)$。设
$$
       r_t=Z_{J^-,t}/Z_{J,t},\qquad r_B^K=Z^K_{J^-,B}/Z^K_{J,B}.
$$
展开被删边的 Fourier 系数，得
$$
 \begin{aligned}
   b_l &=[q;\mathbf1_{n|_E=l}]_{\rm XY}
                   = r_0 w_l C_{J^-,0}(q-\partial l),\\
   a_l &=[q;\mathbf1_{I|_E=l}e^{i\langle B,Y\rangle}]_W/\chi_Y(B)
                   = r_B^K w_l C^K_{J^-,B}(q-\partial l).
 \end{aligned}                                                      \tag{5}
$$
关键是 $q-\partial l$ 的大小可以不受限。只有比较总质量和补边的代价时才需要固定阶数。

取 $B=0$。沿 $J^-$ 到 $J$ 的直线对数微分，各边代价是两个归一角矩的差。用 (4) 的中性二腿版，
$$
            -C |E| M^2\le\log(r_0^K/r_0)\le0.
$$
故 (5) 对每个 $l$ 给 $a_l\ge e^{-C|E|M^2}b_l$。又 $\sum_l(a_l-b_l)\le C_d M^2$，因为这是原图总角矩差，非零总荷时两边均零。合起来 $\sum_l|a_l-b_l|\le C_d(1+|E|)M^2$。先送环面，再用[零磁化温区的正场幂界](convolution.md#角角色的夹逼) $\lim M\le C e^{-b_0/c}$，即得 (1)。

## 共闭倾斜下的复权

若 $\partial B=0$，令 $K_B=c\|B\|_2^2$。由[横向源公式](separation.md#横向源)，在每份 $J$ 上
$$
       C^K_{J,B}(p)=
        \frac{E_{\pi_J} L_k(B)\mu_{k,J}(e^{ip\cdot\theta})}
             {E_{\pi_J} L_k(B)} .
$$
$L_k(B)>0$，分母至少 $e^{-K_B/2}$，二阶矩至多 $e^{K_B}$。因而对任意 $p$，$|C^K_{J,B}(p)|\le C_{J,h}(p)$，对 $\sum|p_x|\le d$ 则由 (4)
$$
             |C^K_{J,B}(p)-C_{J,0}(p)|\le C_d e^{K_B} M.             \tag{6}
$$
对 $r_B^K$ 同样沿线段补边，用 (6) 的二腿版取实部。记 $\delta=(1+|E|)e^{K_B}M$，得
$$
           |\log(r_B^K/r_0)|+|\log(r_B^K/r_h)|\le C\delta .
$$
以下可取 $\delta\le1$。定义
$$
          d_l=r_B^K w_l C_{J^-,h}(q-\partial l).
$$
于是 $|a_l|\le d_l$，$d_l\ge (r_B^K/r_0)b_l$。又
$$
        \sum_l d_l=(r_B^K/r_h) C_{J,h}(q),\qquad
        \sum_l a_l=C^K_{J,B}(q).
$$
由此 $\sum_l|d_l-b_l|\le C_d\delta$，且 $\sum_l(d_l-\Re a_l)\le C_d\delta$。对 $|z|\le D$ 有 $|z-D|^2\le2D(D-\Re z)$。故
$$
      \sum_l|a_l-b_l|
            \le C_d\delta+
              \sqrt{2\sum_l d_l\sum_l(d_l-\Re a_l)}
            \le C_d'\sqrt\delta .                                   \tag{7}
$$
这是对复权取总变差的步骤，单靠逐个固定 $l$ 的小误差在大窗内无法求和。由于 $\chi_Y(B)\le1$，(7) 也控制 $|\Delta_q(f,B)|$。

## 一般倾斜和分母

用[局部化 Hodge 分解 (5)](separation.md#一般源和截断)，对 $B$ 的每条单位边分别作半径 $T=\lceil e^{b_0/(4c)}\rceil$ 的截断后线性相加，
$$
   B=Dv+B_T+E_T,\qquad \partial B_T=0,\qquad
   \|E_T\|_2\le C T^{-1/2}\|B\|_1,
   \qquad \|B_T\|_2\le\|B\|_2+C T^{-1/2}\|B\|_1 .
$$
最后一个不等式用未截断的横向部分为正交投影，各截断的横向交换子也满足同一误差界。先固定 $c$，所有支撑均可嵌入大环面。$Dv$ 所占边数至多 $C T^3 |\operatorname{supp}B|$。由[复源矩界](convolution.md#精确分解)与正权 Cauchy–Schwarz，$E_T$ 在 $|f|\le1$ 下的费用至多 $C\sqrt c\|E_T\|_2$。

对剩下的读数使用精确约束，
$$
       f(I|_E)e^{i\langle Dv,Y\rangle}
        = f(I|_E)e^{-i q\cdot v-i\langle Dv,I\rangle}.
$$
右边作为扩大边集上的函数模仍至多一；把它放进普通 XY，额外相位因 $\partial n=q$ 恒等于一。于是 (7) 给出所需分解，右边暂为 $[q;f(n|_E)]_{\rm XY}\chi_Y(B_T)$。同一论证令 $q=0,f=1$ 即可将 $\chi_Y(B_T)$ 换回 $\chi_Y(B)$。按 (2)，扩窗后 $\delta$ 的上极限至多 $\exp((-b_0/4+o(1))/c)$，截断误差至多 $\exp((-b_0/8+o(1))/c)$，所以 (3) 可取例如 $b=b_0/16$。

由 $K$ 展开中 $(\theta,k)$ 与 $(-\theta,-k)$ 的配对，$\chi_Y(B)\ge e^{-c\|B\|^2/2}$ 对所有实 $B$ 成立。最后用[单边尾](convolution.md#精确分解)在 $E\cup\operatorname{supp} B$ 上的并集界，舍入替换代价至多 $4(|E|+|\operatorname{supp}B|)e^{-1/(8c)}$。结合 (2) 保证两份分母都大于 $e^{-o(1/c)}$ 的同阶下界，完成证明。
