# 中间距离的单极与无质量标量行列式

**研究推导，待复核。** 对[普通 GG 选族](upper.md#结论)补足[局部行列式上界](attenuation.md)的另一面。单极相隔很多格步，物理距离仍趋零。本页只确定这一尺度的额外物质代价，并不给出固定物理分离的单极连续极限。

## 结论

固定整数 $d\ne0$。在相距 $R\ge1$ 格的两个对偶点放 $q=d(\delta_0-\delta_{R e_1})$。同一推导可用一般位移的最短坐标路径。取 $g=e\sqrt\epsilon$，$c=g^2/(4\pi^2)$，固定允许参数及 $|t|\le T$ 的物理质量平方平移，先取各层周期热力学聚点。置
$$
      u=-D G_{\mathbb Z^3}q,\quad E_q=\|u\|^2,\qquad
      H_q=e^{E_q/(2c)}z_q .
$$
取对偶格沿轴的整数路径 $s$，$\partial s=q$，写 $\mathcal R=*d_{\rm ext}$ 为星号后的旋度，
$$
        A=-2\pi\mathcal R^*G_{\mathbb Z^3}s,
           \qquad \mathcal R A=2\pi(u-s).
$$
定义无质量复高斯标量的相对行列式对数
$$
       \mathcal D(q)=\sum_{l\ge1}\frac1l\sum_x
        E_x\left[\mathbf1_{S_l=x}\left(1-\cos\int_{S[0,l]} A\right)\right],
                                                                    \tag{1}
$$
$S$ 是无限格简单游走。每个闭路只看见 $2\pi u$ 的通量模 $2\pi$，与连接串无关。存在仅依赖固定参数和荷的常数，使 $10R\le L\le g^{-2/3}$ 时
$$
 \boxed{\qquad
       |{-\log H_q}-\mathcal D(q)|
                       \le C_{d,T}(g^2L^3+R^2/L).
       \qquad}                                                      \tag{2}
$$
并且 $a_d\log R-C_d\le\mathcal D(q)\le C_d(1+\log R)$，$a_d>0$。取 $L\asymp\sqrt{R/g}$，只要 $R=o(g^{-1/3})$，就得到
$$
        z_q=\exp\{-E_q/(2c)-\mathcal D(q)\}
                     \left(1+O_{d,T}(\sqrt{g R^3})\right) .
                                                                    \tag{3}
$$
在 $R\le g^{-1/3}/20$ 上亦有两侧常数倍比较。以下各次使用有限环面均在固定 $g,L,R$ 下把边长 $n$ 取得充分大，取极限时常数不随 $g,L,R$ 改变。

## 连接与远端回路

有限环面用同一公式把 $G$ 换为周期均值零逆 $G_n$，得 $u_n,A_n$。则
$$
           \mathcal R A_n=2\pi(u_n-s+h),\qquad
                     h=n^{-3}\sum_x s(x).
$$
$h$ 为逐方向的常向量，$\|h\|^2\le C_dR^2/n^3$。在以原点为中心、半径 $L$ 的原格点盒 $\Lambda$ 上及无限格有
$$
    \|A_n\|^2\le C_d R(1+\log R),\qquad
       \sum_{|x|_\infty\ge L/3}|A_n(x)|^2\le C_d R^2/L .            \tag{4}
$$
第一项由 $\|A_n\|^2\le4\pi^2\langle s,G_n s\rangle$ 及路径上 $C/(1+|x|)+C/n$ 的核界。第二项由[梯度界](neumann.md#穿面次数和高斯投影的补充界)逐点求和，$|A_n(x)|\le C_d R/(1+|x|)^2$。极限下同样成立，$A_n$ 逐点趋 $A$。

令 $\mathcal D_\Lambda$ 为 (1) 限制到 $S[0,l]\subset\Lambda$，也就是 $\Lambda$ 的 Dirichlet 磁 Laplace 与普通 Dirichlet Laplace 的行列式对数差。则
$$
              0\le\mathcal D(q)-\mathcal D_\Lambda\le C_d R^2/L .
                                                                    \tag{5}
$$
先看全部长度 $l$ 闭路。从根点正反各走一半，另一半的转移上界 $Cl^{-3/2}$。由于 $d_{\rm ext}^*A=0$，每半的积分为鞅，故对根点求和后
$$
       \sum_x E_x[\mathbf1_{S_l=x}|\textstyle\int A|^2]
                         \le C l^{-1/2}\|A\|^2 .                    \tag{6}
$$
这已给 (1) 的收敛。只计整条路在半径 $L/2$ 外的回路时，令两半于首次进入内盒时停止，同理可在 (6) 右侧改用 (4) 的尾部范数。其它不在 $\Lambda$ 内的回路直径至少 $L/2-O(1)$，其 (6) 上界可再乘 $C e^{-b L^2/l}$。具体地，在从根点正反行的一半上，沿根点 Fourier 变换。固定动量 $p$，对应的积分为振幅 $\widehat A(p)$ 的平面波在路径上的积分。其鞅差至多 $C|\widehat A(p)|$，因为横向关系给出条件均值零，故四阶矩至多 $C l^2|\widehat A(p)|^4$，由有界差指数不等式积分即可。任一半距根点达到 $L/5$ 的概率至多 $C e^{-b L^2/l}$。对该半的积分平方用 Cauchy–Schwarz 和另一半的转移上界。对另半的积分平方，可把有大位移的半程的转移上界改为 $C l^{-3/2}e^{-b' L^2/l}$，因为再切成两半，至少一段相对其始点有 $L/10$ 的位移，从终点逆行时可把常数减半。由 Plancherel 即得带指数的 (6)。乘 $1/l$ 求和只花 $C\|A\|^2/L$。这证明 (5)。

由[每长度估计 (7)](string.md#每一回路长度的相位损失)，(1) 内和也至多 $C_d$，取 $l\le R^2$ 用此界，余下用 (6)，得到所述对数上界。下界由[每个倍增尺度的损失](attenuation.md#每个倍增尺度的损失)在 $r\le c_1 R$ 上给出。

## 行列式给出的下限

这里估计 $-\log H_q$ 的下限。应用[去掉部分标量相互作用](attenuation.md#去掉部分标量相互作用)及[高斯支配](attenuation.md#改权之后的高斯支配)的证明，只用一个包含两点的 $\Lambda$，把全格质量平方增加到 $\mu^2=C_*g^2$，其中 $C_*$ 足够大。证明中的四次项代价仍为 $O(g^2L^3)$，因普通正质量协方差对角至多 $C+1/(n^3\mu^2)$。内盒行列式只改变 $p=6/(6+\mu^2)$，该证明的回路二次式界只要求 $p\le1$。热力学极限后，$\mathcal D_\Lambda$ 加这个小质量所损失的部分至多
$$
       C\mu^2 |\Lambda|\sum_{l\ge1}l^{-3/2}\le C'g^2L^3
$$
因为 $1-p^l\le C\mu^2 l$。而 $g^2 L^2\mathcal D_\Lambda\le C_d g^2 L^3$。于是
$$
                 -\log H_q\ge\mathcal D_\Lambda-C_{d,T} g^2L^3 .
                                                                    \tag{7}
$$
这里没有要求各个荷位于不同盒中，回路的填面仍在同一个可缩盒内。最后用 (5) 即得 (2) 一侧。

## 盒内的条件均值

恢复原模型标量角，写 $\phi_x$ 为复标量，$\mathcal B$ 为全部规范变量及盒外标量。用真实真空期望 $E$，置
$$
      m_x=E(\phi_x\mid\mathcal B),\qquad
      v_x=\text{同一联络和边界值下盒内无质量磁调和延拓}.
$$
在盒外二者均取原标量。由[统一模长尾](../diagonal/density.md#零背景的常模和涨落)，$E|\phi_x|^p\le C_p$ 对固定 $p$ 成立。磁调和延拓 $v_x$ 是从 $x$ 出发的普通游走首出位置标量乘沿途单位相位后取平均，故同样有 $E|v_x|^p\le C_p$。我们需要内部更小的界，
$$
         \sup_{|x|_\infty\le L/2} E|v_x|^2\le C_T/L .                \tag{8}
$$

先估计 $m_x$。在 $x$ 周围半径 $\lfloor L/4\rfloor$ 的子盒，选[局部实势规范](upper.md#两种齐次质量下的模长)，各链的角二阶矩至多 $Cg^2$。在这个规范下取子盒普通 Dirichlet Green 核第 $x$ 列 $w$，盒外延零。在一个实分量上记沿 $w$ 的导数为 $\partial_w$，总作用为 $S$。给定 $\mathcal B$ 时规范已固定，以 $\phi_{x,i}-m_{x,i}$ 作分部积分，再在真空中 Cauchy–Schwarz，
$$
       E|\phi_{x,i}-m_{x,i}|^2\ E\partial_w^2S \ge w_x^2 .
$$
这里已用 $E(\partial_w S)^2=E\partial_w^2 S$。如所引推导，$\sum w_y^2\le C L$，
$G_*-C/L\le w_x\le G_*$，动能和单点势的二阶式满足 $E\partial_w^2 S\le w_x+Cg^2 L$。两个实分量相加，得到
$$
       E|\phi_x-m_x|^2\ge 2G_*-C/L-Cg^2 L .
$$
又由[加法中心误差](center.md#结论)和[物理质量平移](upper.md#两种齐次质量下的模长)，热力学极限下 $E|\phi_x|^2\le 2G_*+C_T(1+N)g^2$。条件方差分解后 $E|m_x|^2\le C_T/L$。在有限环面可在这些界保留随 $n\to\infty$ 消失的误差。

最后以 $K_b$ 表无质量 Dirichlet 磁 Laplace。在条件测度中对标量本身分部积分，
$$
       K_b(v-m)_y=E[(m_{\rm b}^2+4\lambda |\phi_y|^2)\phi_y
                                                  \mid\mathcal B].
$$
右侧的真空 $L^2$ 范数至多 $Cg^2$。按游走路径取模，$|K_b^{-1}(x,y)|$ 被普通 Dirichlet Green 核控制，行和至多 $C L^2$。故 $E|v_x-m_x|^2\le Cg^4L^4\le C/L$，得 (8)。

## 用真空作带荷的试测度

在有限环面给整数面加 $*^{-1}s$，紧联络加 $A_n$ 并补偿取主值的整跳。这个双射使 $X$ 增加 $u_n+h$。用 $H_{q,n}=e^{\|u_n\|^2/(2c)}z_{q,n}$，先积分盒内标量，再在真实真空中对指数用 Jensen。Maxwell 对数代价只余 $\|h\|^2/(2c)$，因 $X\perp u_n$，$h\perp u_n$，$EX=0$。两端都在盒外的键代价平均至多 $C\sum_{\rm 外}|A_n|^2$，由复共轭对称消去正弦，用 $1-\cos a\le a^2/2$ 即得。

在余下含盒内点的键上，写 $Z_{\rm int}(b)$ 为给定外部的盒内积分，$Z_{\rm G}(b)$ 为去掉内点势后的高斯积分，均保留跨界跳跃及两端的对角能。则
$$
   E\log\frac{Z_{\rm int}(b)}{Z_{\rm int}(b+A_n)}
       \le E\log\frac{Z_{\rm G}(b)}{Z_{\rm G}(b+A_n)}
                                    +C_{T}g^2 L^3 .                 \tag{9}
$$
分子用单点势下界 $-Cg^2$。分母在 $b+A_n$ 的条件高斯中 Jensen，协方差对角至多 $G_*$，调和延拓仍有前述四阶矩，故其平均势至多 $Cg^2$ 每点。

高斯积分由两部分组成。行列式的期望对数差是 (1) 的盒内版本，每条回路的 $1-\cos\oint A_n$ 再乘 $E\cos\oint b$，这是由真空的反号对称得到的。因此上极限至多 $\mathcal D_\Lambda$。另一部分是给定边界的最小动能差。联络移到 $b+A_n$ 后仍试用原延拓 $v$，原联络下 $v$ 已经达到最小。取期望后再次由共轭对称消去正弦，代价至多
$$
        C\sum_{xy}|A_n(xy)|^2(E|v_x|^2+E|v_y|^2)
                   \le C_{d,T}R^2/L+o_{n\to\infty}(1).
$$
这里对靠近中心的边用 (8) 和 (4) 的全范数，余下用均匀二阶矩和 (4) 的尾部范数。合并 (9)、外键及 Maxwell 项，送 $n\to\infty$ 就得 $-\log H_q\le\mathcal D_\Lambda+C_{d,T}(g^2L^3+R^2/L)$，与 (5)、(7) 一起证明 (2)。

估计中的 $R^2/L$ 来自盒外的未消去跳跃代价，$g^2L^3$ 来自内盒去掉整个单点势。两者都按绝对值支付。把 $R$ 增加到 $g^{-2}$ 的固定物理尺度时，该估计没有给出有界误差。
