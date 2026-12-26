# 固定能带足以检验带荷旋转

**研究推导，待复核。** 取 GG 普通配平点，在[纯正负单位荷生成的空间](tilted.md#结论)上工作。令 $K_u=H\cosh u+P_x\sinh u$，取
$$
    C_L(u)=\big\|\mathbf1_{K_u\le L}\mathcal M_1(0)
                               \mathbf1_{K_u\le L}\big\|_{\mathcal P},
    \qquad
    A_L(R)=\sup_{0\le u\le R} C_L(u).
$$
对有界 $R,L$，$A_L(R)$ 有限。各个 $u$ 的左右两窗总取相同快度。令 $d_n$ 为[平衡 $2n$ 枚点的最高角频率](degree.md#结论)。

## 结论

对每个固定 $s>0$，
$$
 \boxed{\quad
 \lim_{u\to\infty}\frac{\log\|e^{-sK_u}\mathcal M_1(0)e^{-sK_u}\|}{u}
    =\frac12\sup_{n\ge1}\frac{d_n}{n}
    =\sup_{L<\infty}\liminf_{R\to\infty}\frac{\log^+ A_L(R)}{R} .
 \quad}                                                            \tag{1}
$$
共同值为无穷或四的非负整数倍。有限时，对一切充分大的固定 $L$，有
$$
                    c_L e^{p u}\le C_L(u)\le C_L' e^{p u}
                                  \qquad(u\ge0),                    \tag{2}
$$
这里 $p$ 是 (1) 的值。

因而**全部整数点核及热场、磁通混合核含接触项在所有齐次质量旋转协变**，当且仅当对每个正整数 $L$ 都有
$$
                  \boxed{\quad
                     \liminf_{R\to\infty}e^{-4R}A_L(R)=0 .
                        \quad}                                     \tag{3}
$$
各能带的快度列可以不同，不要求关于 $L$ 的一致估计。若 (3) 成立，实际上每个 $C_L$ 都对快度恒定。这里尚未证明 GG 满足 (3)。

## 周期整函数在实轴上的稀疏控制

设 $g(z)$ 整，虚周期 $i\pi/2$，且 $\log^+|g(z)|\le C e^{|\Re z|}$。若有 $R_j\to\infty$ 使
$$
                     \sup_{|x|\le R_j}|g(x)|\le C_1 e^{b R_j},
                               \qquad b\ge0,                       \tag{4}
$$
则 $g$ 是 $\sum_{4\mid l,\ |l|\le b} a_l e^{lz}$。

先只求次数有限。在 $|\Re z|\le R=R_j,\ 0\le y=\Im z\le\pi/2$ 的矩形中，用上盖
$$
  \log C_1+bR+
      C_2 e^R\frac{\cosh(3x/2)}{\cosh(3R/2)}
                                   \cos\big(3(y-\pi/4)/2\big)
$$
控制 $\log|g|$，放大 $C_1$ 到至少一。余弦有正下界，故 $C_2$ 可固定。于 $|x|\le R/4$，末项趋零。用虚周期取 Fourier 系数，在 $x=\pm R/4$ 得 $|l|>4b$ 的系数为零。既是有限 Laurent 和，在实轴正负两端都由实际最高项控制，(4) 再把次数压到 $b$。故若 (4) 可对任意 $b>b_0$ 沿各自的列使用，次数至多 $b_0$。

## 由固定能带恢复角系数

令 $p_*$ 为 (1) 最右侧。设它有限。对每个固定 $n$，取[同向点链](chain.md#总谱)的任意 $A,c_j,y_j$，包括任意高阶的独立位移导数。取该页末节任意紧支光滑 $\chi,\eta$。平滑后的整函数
$$
        g(z)=\int\eta(v)\mathcal U_A(z+v)[\chi]\,dv
$$
由[能带界 (6)](chain.md#固定的倾斜能量窗)满足
$\sup_{|x|\le R}|g(x)|\le C A_L(R)^{2n}$，其中 $L$ 可依赖全部已选数据。因而 (4) 对任意 $b>2n p_*$ 成立，$g$ 只有 $|l|\le 2n p_*$ 的模式。此处先固定所有测试，再为这**一个**窗取下极限。以 $\eta$ 逼近原点质量，局部一致收敛，故[总快度谱密度](chain.md#圆上的-green-公式)满足
$$
              W_A(z)=\sum_{\substack{4\mid l\\ |l|\le 2n p_*}}
                                  w_l\, e^{(l+w)z} .                \tag{5}
$$
$w_l$ 是质量分布，因为可在一个虚周期内对 $\mathcal U_A$ 取 Fourier 系数。这里 $w=\sum_j(a_j-b_j)$ 是所作导数的旋转权。

取 $r>0$，先保留任意质量窗 $\chi$，用 (5) 计算 $Z=(r\cos\theta,r\sin\theta)$ 处的 (1) 型积分，$|\theta|<\pi/2$。每项给出
$$
   w_l\left[\chi(\lambda)
       \int_{\mathbb R} e^{(l+w)\xi}
                      e^{-r\lambda\cosh(\xi-i\theta)}d\xi\right]
     = e^{i(l+w)\theta}
          w_l\left[\chi(\lambda)\int_{\mathbb R}e^{(l+w)\xi}
                                      e^{-r\lambda\cosh\xi}d\xi\right].
                                                                    \tag{6}
$$
确实质量紧支离零，有允许所有固定阶质量导数的双指数下降，故可移轮廓。应用[谱密度公式 (4)](chain.md#圆上的-green-公式)时可先在快度上作光滑紧截断，再用 (5) 及原谱在正传播下的指数尾分别撤去。由四分之一旋转关系得到整个角圆上的 (6)。再令质量窗趋一，下端保留在 $\lambda_*/2$ 以上，上端按普通放大撤去。原谱的带界保证每个正时间图上收敛，整个角圆可用有限个图。有限维角多项式空间对逐点有限极限封闭。故
$$
           \theta\longmapsto e^{-iw\theta} f_A(r\cos\theta,r\sin\theta)
$$
只有 $|l|\le 2n p_*$ 的模式。

这算出的恰是 $\theta\mapsto F(R_\theta Z_1,\dots,R_\theta Z_k)$ 先作独立位移导数 $A$，再在 $(c_jr,0,y_j)$ 取值。于是原角函数每个更高频率的系数，在这些点的**全部** $t_j,x_j$ 混合偏导都为零。因为 $y_j$ 任意，也可对其微分。实轴 Fourier 系数在互离配置空间实解析，所以它们在全空间恒为零。这一步只利用同向点链及其各阶横向变化，不假设共线点集含有开集。得到
$$
                             d_n\le 2n p_* .                        \tag{7}
$$

## 从板回到固定能带

记[固定宽度增长定理](quantum.md#结论)的共同值为 $p$，$b_s(u)=\|e^{-sK_u}\mathcal M_1 e^{-sK_u}\|$。直接在截断能带上撤两段传播，
$$
                            C_L(u)\le e^{2sL} b_s(u).
$$
故 $p_*\le p$。反向在 $p_*<\infty$ 时由 (7)，否则自动成立。证得 (1)。

设 $p<\infty$。按该定理，$b_s(u)\ge c_s e^{pu}$ 且 $b_{s/2}(u)\le C_{s/2}e^{pu}$。在板的两端同时压到 $K_u\le L$，舍去的部分按左端超窗和右端超窗分成两项，范数至多 $2e^{-sL/2} b_{s/2}(u)$。取 $L$ 充分大，剩余范数至少 $(c_s/2)e^{pu}$，并且至多 $C_L(u)$。这给 (2)。

若 (3) 成立，则 $p_*\le4$，故 $p$ 有限。(2) 排除恰等于四的情形，再用增长指数的量化得 $p=0$。按[全旋转及推进](tilted.md#结论)，全部所述旋转成立且 $C_L(u)=C_L(0)$。反向也由同一推进直接得到。整个证明中总谱的正下界只在[点链质量变量](chain.md#总谱)使用，故以配平点作本页的唯一测试质量已经足够。
