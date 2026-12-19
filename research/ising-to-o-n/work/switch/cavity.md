# 两个共同负洞与偶路上的后验

这里给出[单侧随机源](random.md)的删路解释，并把共同洞增加一个时的路径律算成两个单洞律的混合加上一个可定量控制的误差。结论适用于任意非负权平衡二分匹配图。从克隆图应用时，本页的共同洞必须是**同一枚克隆**，不能只指定物理坐标相同。

## 向量

采用[两点割线](../dimer-hit/secant.md)的图 $H$、完美匹配配分函数 $Z>0$、路径权 $w(\gamma)$。正侧取 $f\ge0$，负侧各点 $k$ 取
$$
u_k=G_{fk},\quad F_{kl}=F_{ff;kl},\quad R_{kl}=u_k u_l-F_{kl}/2 .
$$
同一洞在一份匹配中不能重复删除。以下 $k\ne l$。在所有有序正正偶路 $\gamma:i\to j$ 上，以计数测度作内积，零长路也保留。写 $H_\gamma$ 为删去整路后的图，$c_\gamma=\sqrt{f_i f_j w(\gamma)}/Z$。定义非负向量
$$
U_k(\gamma)=c_\gamma Z(H_\gamma-k),\qquad
V_{kl}(\gamma)=c_\gamma\sum_p f_p Z(H_\gamma-\{p,k,l\}).
$$
这里 $p$ 在正侧，被删去或重复的洞一律给零。再取 $V_{kk}=0$。

**精确内积。** 有
$$
\begin{aligned}
\langle U_k,U_l\rangle&=R_{kl},\qquad \|U_k\|^2=u_k^2,\\
\|V_{kl}\|^2&=F_{kl}^2/2,\qquad
\langle U_k,V_{kl}\rangle=u_k F_{kl}/2 .
\end{aligned}\tag{1}
$$
第一行来自[匹配路换色](../sector/matching.md)，把两个正洞相连的路径取出。当 $k=l$ 时必有此配对。第二行首式在两份匹配上各删正洞 $i,p$ 与 $j,q$，两边都删负洞 $k,l$。每份的两枚正洞有序，按 $f$ 加权。两个公共负洞先接成零长路，$i$ 只能接 $j$ 或 $q$，后两者交换标签保权，故恰有一半质量接 $j$。取出这条路即得平方。最后一式用红色删 $i,k$、蓝色删 $j,p,k,l$。公共 $k$ 单独成路，$i$ 仍只能接蓝色正洞 $j,p$ 中之一，交换二者保权。以上论证允许来自不同颜色的正洞重合，重合时先接零长路。

## 混合和分辨

令 $E_{kl}=V_{kl}-u_l U_k-u_k U_l$。由 (1)，包括 $k=l$ 在内，
$$
\boxed{\quad \|E_{kl}\|^2=2R_{kl}^2+2u_k u_l R_{kl}.\quad}\tag{2}
$$
若 $u_k u_l>0$，记 $\delta=R_{kl}/(u_k u_l)\in[0,1]$。令 $P_k=U_k^2/u_k^2$，$P_l=U_l^2/u_l^2$。若 $\delta<1$，再令 $P_{kl}=2V_{kl}^2/F_{kl}^2$。则
$$
\boxed{
\sum_\gamma\sqrt{P_k(\gamma)P_l(\gamma)}=\delta,\qquad
\left\|P_{kl}-\tfrac12(P_k+P_l)\right\|_{\rm TV}\le C\sqrt\delta .
}\tag{3}
$$
这里总变差取概率差的半个 $\ell^1$ 范数。为证第二式，当 $\delta\le1/2$ 时先由 (2) 以 $\sqrt{P_k}+\sqrt{P_l}$ 替代 $V_{kl}/(u_ku_l)$，$\ell^2$ 误差至多 $2\sqrt\delta$。两边平方后的 $\ell^1$ 差由 Cauchy–Schwarz 控制，交叉项的总量恰为 $2\delta$。再用 $F_{kl}=2u_k u_l(1-\delta)$ 归一化即可。其余 $\delta$ 只需平凡界一。

因而当 $\delta\to0$ 时，共同负洞由一枚增加到两枚，取出的指定正正路的分布逼近两个单洞律的等权混合。而且这两种单洞分布彼此几乎可完全分辨。以较大的 $P_k,P_l$ 作判别，两类错误概率的和至多 $\delta$。这里的判别使用整条有序路径，并未把可分辨性提升为局部空间可分辨性。

## 删路响应

在 $P_k$ 下，余图 $H_\gamma-k$ 有完美匹配。记其从正窗 $f$ 到负点 $l$ 的两洞比为 $g_l^\gamma$，端点已被删时取零。由于 $V_{kl}/U_k=g_l^\gamma$，有
$$
\mathbb E_{P_k}g_l^\gamma=u_l(1-\delta),\qquad
\mathbb E_{P_k}\left[\left(\frac{g_l^\gamma}{u_l}-1\right)_-^2\right]
\le 2\delta(1+\delta) .
\tag{4}
$$
首式用 (1)，后式以 $U_l\ge0$ 和 (2) 直接得到。还可比较整个绝对偏差，
$$
\mathbb E_{P_k}\left|\frac{g_l^\gamma}{u_l}-1\right|
\le\delta+\sqrt{2\delta(1+\delta)}.
$$
因为 $\mathbb E_{P_k}[(u_k/u_l)U_l/U_k]=\delta$。所以在 $\delta\to0$ 的情形，余图上的响应与原图响应在 $L^1(P_k)$ 中相同到相对小量。这不意味着二次偏差也趋零。若 $V_{kl}$ 的支撑包含在 $U_k$ 的支撑内，(1) 给 $\mathbb E_{P_k}(g_l^\gamma/u_l)^2=2(1-\delta)^2$，接近二而非一。一般情形只能将这个等号换成不超过。

## 高斯加权的尺度

对 $w_k\ge0$ 令 $r=\sum w_k u_k^2>0$，以 $\pi_k=w_k u_k^2/r$ 独立抽 $k,l$。令 $W=\operatorname{diag}w$。则
$$
\mathbb E_{\pi\otimes\pi}\delta^2
=\operatorname{tr}(WRWR)/r^2.
$$
在这里 $\delta(k,k)=1$。故若平方迹为 $o(r^2)$，则 (3)、(4) 的误差均依概率趋零，包括重复洞的概率趋零。

另有到单侧谱的直接联系。取负源 $b$ 的分量为独立 $N(0,w_k)$。用[偶路割线公式](../dimer-hit/secant.md#单参数的正谱)，有
$$
p_4(f,b)=\tfrac14\left\|\sum_{kl} b_k b_l E_{kl}\right\|^2.
$$
事实上右端是偶路余配分比向量在正源沿 $f$ 变化时的导数平方。系数恒等式在全部正 $b$ 上成立，因双方为多项式，故有符号 $b$ 也成立。高斯取平均时对角贡献为 $\|\sum_k w_k u_k U_k\|^2$，另两种配对用 (2)。得到
$$
\mathbb E_b p_4(f,b)=
\sum_{kl}w_k w_l\big(R_{kl}^2+2u_k u_l R_{kl}\big).
$$
因此单克隆情形有精确式，而非只用整个物理点时的上界。该式不说明删去路径后第二条独立路径的命中概率接近原值。特别是 (4) 的一阶稳定容许由极少数路径承担显著二阶矩。
