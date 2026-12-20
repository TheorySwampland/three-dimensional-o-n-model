# 四个分离层控制四阶预测矩

在[三阶矩引理](crossingmoment.md)中，把非负测试从一次绝对值改为平方。这样原本用于四层估计的二范数可以完全用上。以下证明对任意状态空间适用。

取平稳可逆 Markov 核 $P$，假设其二范数谱包含在 $[0,1]$。关于平稳概率取范数。取整数 $N\ge1$，实观测 $q$ 和正数列 $A(1),\ldots,A(N)$。假设对于 $1\le t\le r\le N$ 和任意整数 $u\ge t$，
$$
 A(t)\le C_0(r/t)^\gamma A(r),\qquad
 \|q\|_4\le C_0 A(1),\qquad \|P^t(qP^u q)\|_2\le C_0 A(t)^2,\qquad
 0\le\gamma<3/4.                                                     \tag{1}
$$
最后一个范数的平方正是时刻 $-t-u,-t,t,t+u$ 的四点矩。结论是
$$
 \boxed{\qquad \|P^t q\|_4\le C A(t)\qquad(1\le t\le N),\qquad}       \tag{2}
$$
常数只依赖 $C_0,\gamma$。相比三阶结论，同时放宽了允许的指数。这里需要原观测在一层上的四阶界，在[格点应用](localcost.md#正转移在有限时间区间的控制)中已经有这个输入。

## 离散时间正则性

置 $L=I-P$，则
$$
 \|L P^n\|_{4\to4}\le C/(n+1).                                       \tag{3}
$$
先看 $e^{-zL}$。对任意复数 $a,b$，
$$
 \Re\big[(|a|^2\bar a-|b|^2\bar b)(a-b)\big]
 \ge \tfrac12(|a|^2+|b|^2)|a-b|^2 .
$$
两边之差是 $(|a|^2-|b|^2)^2/2$，且左边括号内乘积的模至多为右边的四倍。按平稳一步对称律积分，得 $\Re\int |f|^2\bar f e^{i\theta}Lf\ge0$ 对 $|\theta|\le c$ 成立。求作用后四次方范数关于时间的导数就得该扇形内的四范数收缩。$L$ 有界，故 Cauchy 估计给 $\|Le^{-mL}\|_{4\to4}\le C/m$，$m\ge1$。

在二范数上，$\|LP^m\|$ 和 $\|P^m-e^{-mL}\|$ 均为 $O(1/m)$。后者用 $0\le e^{-mx}-(1-x)^m\le C m x^2 e^{-(m-1)x}$，$x\in[0,1]$。在无穷范数上两者至多二，插值得四范数上均为 $O(m^{-1/2})$。取 $m=\lfloor n/2\rfloor\ge1$，写成
$$
 LP^n=P^{n-m}Le^{-mL}+(LP^{n-m})(P^m-e^{-mL}).
$$
这就证明 (3)，其余两项 $n=0,1$ 由收缩得到。

记 $(X,Y)$ 为相隔 $l$ 步的平稳链状态，$\delta_l f=f(Y)-f(X)$。对实函数，
$$
 \|\delta_l f\|_4^4\le 8\|f\|_4^3\|(I-P^l)f\|_4,\qquad
 \|\delta_l h\|_2^2\le 2\|h\|_2\|(I-P^l)h\|_2 .
$$
第一式用 $|a-b|^4\le4(a-b)(a^3-b^3)$。又由给定 $X$ 的条件协方差和 Hölder，
$$
 \|P^l(hg)-(P^lh)(P^lg)\|_{4/3}
 \le 4\|\delta_l h\|_2\|\delta_l g\|_4.                              \tag{4}
$$
把 $h(Y),g(Y)$ 各自减去在 $X$ 处的值，再减条件均值，范数至多为相应增量的两倍。

## 平方测试

令 $M=\max_{1\le t\le N}\|P^t q\|_4/A(t)$，可设 $M\ge1$，记 $R$ 为达到最大值的指标。置
$$
 f_j=P^j q/(M A(R)),\qquad a_j=\max(1,(R/(1+j))^\gamma).
$$
由 (1)、最大值性质和 $j>R$ 时的收缩，
$$
 \|f_R\|_4=1,\quad \|f_j\|_4\le C a_j,\qquad
 \|\delta_l f_j\|_4\le C(l/(1+j))^{1/4}a_j .                         \tag{5}
$$
最后一式在时间前半段用范数界，后半段用 (3) 估计 $Lf_j$，再用望远镜和四阶增量界。$j=0$ 用直接范数界即可。

取固定小量 $0<\epsilon<1/4$，$m=\lfloor\epsilon R\rfloor$。若 $R<2/\epsilon$，则 (1) 给 $M\le C (2/\epsilon)^\gamma$。以下 $m\ge\epsilon R/2$。令
$$
 B=(I+RL)^{-1}=\sum_{j\ge0}c_jP^j,\qquad
 c_j=(1+R)^{-1}(R/(1+R))^j,\qquad v=B f_m,\qquad h=B(v^2).
$$
$\sum_j c_j a_j\le C$ 故 $\|v\|_4+\|h\|_2\le C$。由 $RLh=v^2-h$ 及二阶增量界，
$$
 \|\delta_l(P^i h)\|_2\le C(l/R)^{1/2}\qquad(i\ge0).
$$
由 $h\ge0$ 和逐点 $2vLv-L(v^2)=P(v^2)-2vPv+v^2\ge0$，有
$$
 2\langle f_m,hv\rangle\ge\langle v^2,2h+RLh\rangle
 =\langle v^2,h+v^2\rangle\ge\|v\|_4^4\ge c .                        \tag{6}
$$
最后一步用 $1=\|(I+RL)P^{R-m}v\|_4\le C\|v\|_4$，由 (3) 得到。此处各常数独立于 $\epsilon$。

## 移过一层

给定 $j\ge0$，令 $k=m+j$。对 $0\le s\le m$ 置
$$
 F_s=\langle f_s,(P^{m-s}h) f_{m+k-s}\rangle .
$$
(1) 给 $|F_0|=|\langle P^m(f_0 f_{m+k}),h\rangle|\le C M^{-2}\epsilon^{-2\gamma}$。从零先走到一，再逐次加倍，末步截在 $m$。一步 $s\to s+l$ 上，取 $H=P^{m-s-l}h,\ G=f_{m+k-s-l}$。由可逆性及 (4)、(5)，
$$
 \begin{aligned}
 |F_{s+l}-F_s|
 &=|\langle f_s,P^l(HG)-(P^lH)(P^lG)\rangle|\\
 &\le C a_s (l/R)^{1/2}\big(l/(1+k)\big)^{1/4}a_k .
 \end{aligned}
$$
由于 $3/4-\gamma>0$，二进求和给
$$
 |F_m-F_0|\le C \epsilon^{3/4-\gamma}
 \left(1+(R/(1+k))^{1/4+\gamma}\right).
$$
括号按 $c_j$ 的平均有一致上界，因为 $1/4+\gamma<1$。以 $c_j$ 平均 $F_m$ 得 $\langle f_m,hv\rangle$。因此由 (6)，
$$
 c\le C M^{-2}\epsilon^{-2\gamma}+C\epsilon^{3/4-\gamma}.
$$
先取固定 $\epsilon$ 吸收末项，即得 (2)。

具体地，[单尺度荷二定理](localcost.md)中以 $A(t)=R b(R/t)^{1/2+\sigma/\rho}$ 代入，那里同层四阶矩是由分离估计在截断距离一给出的。其逐腿权推导只用 $\sigma<\rho$，横向二环求和只用 $3+2\sigma/\rho>2$。故预测估计 (5) 中的三范数可升到四范数，且该文 (1)–(9) 中允许的范围可扩大为 $0<\sigma<\rho/4$。末段仍有 $\sigma<1/2$，因为 $\rho\le2$。用 $\|H\|_{4/3}\le\|H\|_1^{1/2}\|H\|_2^{1/2}$ 还可将该文最后的 $C\theta^{1/3}$ 改成 $C\theta^{1/2}$。
