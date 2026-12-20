# Q1　用紧支撑测试从两点方程中取出对角乘子

以下是[局部能量方程](leg.md)所需的格林函数估计。对一般局部误差给出定量结论。关键是截断后对角乘子的系数仍精确。研究推导待复核。

## 一　结论

$\mathcal L$ 为 $\mathbb Z^3$ 正格点 Laplace 算子，$b$ 落在固定正紧区间，$G=(b\mathcal L)^{-1}$ 指其平移不变格林核。概率 Haar 傅里叶约定下，令
$$
 \lambda(p)=2\sum_{i=1}^3(1-\cos p_i),\qquad
 \widehat G=\frac1{b\lambda},\quad
 P(p)=\frac1{(\widehat G*\widehat G)(p)},\quad P(0)=0,
 \qquad \widehat{D^*}=2P\widehat G.
$$
这里星号卷积为动量卷积。特别 $|D^*_j|\le C(1+|j|)^{-2}$。令 $Q_r(z)$ 为最大范数闭盒。对 $r\ge4$ 和 $z\in\mathbb Z^3$，存在实核 $T_{jk}$ 支撑在 $Q_r(z)^2$ 上，满足
$$
 \begin{aligned}
 \sum_k T_{jk}G(j-k)&=\mathbf1_{j=z},\\
 \sum_k |T_{jk}|&\le C(1+|j-z|)^{-2}, \qquad \sum_{jk}|T_{jk}|\le Cr,\\
 \left|\sum_k T_{0k}-D^*_z\right|&\le C/r^2 .                       \tag{1}
 \end{aligned}
$$
对任意有界对称 $R_{jk}$，只要 $R_{jj}=0$，就有
$$
       \left|b\sum_{jk}T_{jk}\mathcal L_j R_{jk}\right|
                       \le C\|R\|_\infty/r.                          \tag{2}
$$
$R$ 只需给在多一圈的盒内，可对称补零。因而若该盒内
$$
       b\mathcal L_jR_{jk}=\mathbf1_{j=0}w_k-D_jG(j-k)+E_{jk},
$$
则
$$
 |D_z-D_z^*|\le C(1+\|R\|_\infty)/r
       +\sum_k|T_{0k}|\,|w_k-1|+\sum_{jk}|T_{jk}|\,|E_{jk}| .        \tag{3}
$$

## 二　未截断的核

先令中心为零。记 $p_l$ 为 $P$ 的傅里叶系数，$H$ 为六维算子 $b(\mathcal L_j+\mathcal L_k)$ 的格林核。置
$$
 \Phi_{jk}=\sum_l p_l H(j-l,k-l),\qquad
 \widehat\Phi(\xi,\zeta)=\frac{P(\xi+\zeta)}{b(\lambda(\xi)+\lambda(\zeta))}.
$$
则
$$
 \begin{aligned}
 b(\mathcal L_j+\mathcal L_k)\Phi_{jk}&=p_j\mathbf1_{j=k},\\
 2\sum_k\Phi_{jk}G(j-k)&=\mathbf1_{j=0},\qquad
 2\sum_k\Phi_{jk}=D^*_j .                                            \tag{4}
 \end{aligned}
$$
第二式对总动量 $v=\xi+\zeta$ 用
$$
 2P(v)\int\frac{\widehat G(q)}{b(\lambda(v-q)+\lambda(q))}\,dq
 =P(v)\int\widehat G(q)\widehat G(v-q)\,dq=1\qquad(v\ne0).
$$
只须将 $q,v-q$ 的两个式子平均。积分换序可先固定 $j$，$\Phi_{jk}$ 对 $k$ 绝对可和（见下），将 $G(j-k)$ 写成傅里叶积分。双积分绝对收敛也由上式的非负性得到。第三式用 $\sum_k H(j,k)=G(j)$，这可以由两坐标的连续时间随机游走热核乘积直接积分。

详细记录核估计。对任意固定阶 $h$ 的动量导数，零附近有
$$
 (\widehat G*\widehat G)(v)\asymp |v|^{-1},\qquad
 |\partial^h(\widehat G*\widehat G)(v)|\le C_h |v|^{-1-h},
 \qquad |\partial^h P(v)|\le C_h |v|^{1-h}.
$$
下界只积 $|q|\le |v|/4$ 即可。上界将奇点 $0,v$ 用半径 $|v|/3$ 的光滑截断分开，在每一处以奇点为局部变量原点，将导数落于另一因子和截断。余下按 $|q|\gtrsim |v|$ 径向积分，得同一上界。离零紧集上一样分开奇点。故任意固定阶格点差分 $\nabla^h$ 满足
$$
 |\nabla^h p_l|\le C_h(1+|l|)^{-4-h},\quad
 |\nabla^h H(x)|\le C_h(1+|x|)^{-4-h},\quad
 |\nabla^h G(j)|\le C_h(1+|j|)^{-1-h}.
$$
确实 $d$ 维符号的第 $n$ 阶导数若为 $O(|v|^{\alpha-n})$，$\alpha>-d$，则半径 $s$ 的光滑二进环带经分部积分贡献至多 $C_M s^{d+\alpha+h}(1+s|l|)^{-M}$，求和即可。对 $2P\widehat G$ 用 $\alpha=-1$ 就得到 (1) 前的 $D^*$ 界。另有 $p_l=p_{-l},\ \sum_l p_l=0$。

记 $R=1+\max(|j|,|k|),\ d=1+|j-k|$（此段 $R$ 表示距离尺度）。记 $\nabla_c$ 为 $j,k$ 同时平移的差分。对 $h=0,1,2$，
$$
 \begin{aligned}
 |\nabla_c^h\Phi_{jk}|&\le C(R^{-5-h}+R^{-4-h}d^{-1}),\\
 |\nabla_j\Phi_{jk}|+|\nabla_k\Phi_{jk}|
             &\le C(R^{-6}+R^{-4}d^{-2}).                            \tag{5}
 \end{aligned}
$$
证明时把 $p$ 用偶光滑截断分成 $|l|\le R/3$ 和 $|l|\ge R/4$ 两份，计算当前差分时保持 $R$ 固定。第一份在 $H$ 或其相应差分上减去零位平移，用偶性配成二次差。因截断总质量为 $O(R^{-1})$，绝对二次矩为 $O(R)$，得到各行第一项。第二份中同时平移的差分可转到截断后的 $p$ 上，给 $C R^{-4-h}$。再用
$\sum_l(1+|j-l|+|k-l|)^{-4-n}\le C d^{-1-n}$
处理 $H$ 和单坐标差分（$n=0,1$），得到第二项。由此 $\sum_k |\Phi_{jk}|\le C(1+|j|)^{-2}$，而 $R\asymp r$ 的环带上 $\sum|\Phi|\le Cr,\ \sum|\nabla_j\Phi|\le C$。

## 三　修正截断造成的系数误差

用光滑截断 $0\le\chi\le1$，在 $Q_{r/2}$ 等于一，在 $Q_r$ 外为零，各阶差分为 $O_h(r^{-h})$。定义
$$
 A_j=\mathbf1_{j=0}-2\chi_j\sum_k\chi_k\Phi_{jk}G(j-k)
     =2\chi_j\sum_k(1-\chi_k)\Phi_{jk}G(j-k),\qquad
 M_j=\sum_k\chi_k G(j-k).
$$
取
$$
            T_{jk}=2\chi_j\chi_k\Phi_{jk}+\frac{A_j\chi_k}{M_j}.     \tag{6}
$$
特别 $T$ 无须对称。第一条 (1) 现在严格成立。对 $h\le2$ 有
$$
 |\nabla^h A_j|\le C r^{-3-h},\qquad
 M_j\asymp r^2,\quad |\nabla^h M_j|\le C r^{2-h}
          \quad(j\in Q_{r+2}).
$$
对 $A$ 的第二个表达式，同时平移 $j,k$，使 $G(j-k)$ 不被微分。$|k|\asymp r$ 时 (5) 乘 $G$ 仅须求和 $r^{-5-h}d^{-1}+r^{-4-h}d^{-2}$，得所需次数。更大半径的环带作几何求和，差分落在 $\chi$ 上时用截断界。对 $M$ 将差分全移到 $\chi$。下界用 $G(x)\ge c/(1+|x|)$，例如取 $t\asymp (1+|x|)^2$ 的热核积分。此处热核下界由傅里叶积分缩放 $p\mapsto p/\sqrt t$，在 $|x|\le C\sqrt t$ 上一致趋向严格正的高斯密度乘 $t^{-3/2}$，有界小时间段由游走的正性处理。

因此修正项为 $O(r^{-5})$，对 $j$ 的二阶差分为 $O(r^{-7})$，其行绝对和至多 $C/r^2$。截去 $|k|>r/2$ 的原行尾对 $|j|\le r/4$ 也是 $O(r^{-2})$，而 $|j|\ge r/4$ 时整行已是 $O(r^{-2})$。恢复任意中心 $z$，即把 (6) 的 $j,k$ 同时减去 $z$。由 (4) 及偶性得到 (1)。

最后在 (2) 将 $\mathcal L_j$ 分部到测试核。修正项花费 $O(r^6 r^{-7})$。第一项用对称性换成
$b(\mathcal L_j+\mathcal L_k)(\chi_j\chi_k\Phi_{jk})$。两阶差分全落在 $\Phi$ 上时，(4) 给出的对角项与 $R_{jj}=0$ 相消。其它项支撑于尺度 $r$ 的环带，绝对和至多
$$
         C r^{-2}\sum_{R\asymp r}|\Phi|
       + C r^{-1}\sum_{R\asymp r}(|\nabla_j\Phi|+|\nabla_k\Phi|)
        \le C/r .
$$
这里环带中的 $R$ 沿用 (5) 的尺度记号。故 (2) 成立。
