# 只有一根空轴时的两个反例

**有限图推导，待复核。** 取单位圆周自旋 $s_i=(X_i,x_i)$，两色都不乘 $\sqrt2$，作用为
$$
      \sum_{i<j}J_{ij}(X_iX_j+x_i x_j)+
                    \sum_i\left(\alpha_i x_i-\xi_i x_i^2/2\right),
        \qquad J_{ij}\ge0,\quad \alpha_i\in\mathbb R,\quad \xi_i\ge0 .
$$
这对应[单未读磁轴的直线报告](../cascade/oneaxis.md#终局圆周)后假设所有剩边都达到相同正耦合的情形。给定非负单位方差磁窗 $M=X_f$，记
$$
   \Delta=1-\langle M^4\rangle/3,\qquad
   c_i=\operatorname{Cov}(M^2,x_i),\qquad
   d_i=\operatorname{Cov}(M^2,X_i^2)
                      =-\operatorname{Cov}(M^2,x_i^2).
$$
将标量轴的符号规范成 $c_i\ge0$，并假设剩边在该规范下铁磁，仍不足以下述任一结论。反例均取 $\xi=0$，只涉及这一剩余图类，不声称一定由某个具体格点图的报告产生。

## 单点二次收缩的符号和上界

不存在对这一类图在 $\Delta\to0$ 时成立的逐点比较
$$
        0\le d_i,\qquad
        d_i\le C(c_i^2+\|\Pi(if,if)\|).
$$
这里 $\Pi$ 是只留[两条指定空轴桥](../reconnect/emptyaxis.md#指定接法的二次型)各自从 $i$ 接到 $f$ 端的读数，桥的常数定标不影响结论。两条不等式分别失效，第二条在全部场同号时也会失效。

取两点 $i,j$，只连强度 $J>0$ 的一边，固定 $\alpha_j<0$，$\alpha_i\ne0$。先不归一，取磁窗 $X_j$。单点律中
$$
      a_k=\operatorname{Cov}_0(X_k^2,x_k)
                         =-\operatorname{Cov}_0(x_k^2,x_k)
$$
和 $\alpha_k$ 严格异号，因为给定 $|x_k|=r$ 后 $x_k$ 的均值为 $r\tanh(r\alpha_k)$，严格单调。下标零指 $J=0$。在 $J=0$ 处微分，因 $X$ 的反号对称性有
$$
   \operatorname{Cov}_J(X_j^2,x_i)=J a_j\operatorname{Var}_0(x_i)+O(J^2),
    \qquad
   \operatorname{Cov}_J(X_j^2,X_i^2)=J a_j a_i+O(J^2).
$$
两条 $i\to j$ 的指定桥都必须经过这条边，故总权 $O(J^2)$，也可直接用有限图的绝对收敛级数。

取 $n$ 份独立这样的两点图，$J=J_n\downarrow0$，令 $M$ 为 $n$ 枚 $X_j$ 之和再按方差归一。单点方差远离零，独立有界求和得 $\Delta\to0$。每份的 $c_j\asymp 1/n,\ c_i\asymp J_n/n$ 均为正，而 $d_i$ 绝对值同阶于 $J_n/n$，符号与 $\alpha_i$ 相反，指定桥权仅 $O(J_n^2/n)$。当 $\alpha_i>0$ 就反驳非负性，$\alpha_i<0$ 则反驳上界。若需连通，可逐图取足够小的正边连接各份，保留上述严格比较。

## 平均场中用标量平方恢复空轴的磁平方

取 $n$ 个点，$J_{ij}=\beta/n$，$\beta>2$ 固定，场 $\alpha_i=-H/n$，$H=n^{1/4}$。记 $\bar X,\bar x,\overline{x^2}$ 为三种算术平均。存在常数 $m,\kappa>0$ 使
$$
 \boxed{\begin{gathered}
       M_0=\sqrt{H/m}\,\bar X\ \Longrightarrow\ \mathcal N(0,1),\\
       H\big(\overline{x^2}-\langle\overline{x^2}\rangle\big)
                      +\kappa(M_0^2-1)\longrightarrow0
                                  \quad\text{在 }L^2 .
 \end{gathered}}                                                       \tag{1}
$$
所有固定磁矩也收敛。对方差精确归一成 $M$ 后，$H c_i\to1,\ H d_i\to2\kappa$。因此仅有 $\Delta\to0,\ h_i\ge0,\ \sum h_i^2\to0$ 时，不能排除 $\sum h_i x_i^2$ 恢复常数减去正倍的磁平方，这里 $h_i=H/n$。

写 $I_j(r)=\int_{-\pi}^{\pi} e^{r\cos u}\cos(j u)\,du/(2\pi)$。按[完全图的高斯配方](../plateau/curie.md#条件图的两个独立辅助场)，再将辅助场平移 $-(H/n)e_x$，给定 $r,\theta$ 后，各点独立，单点场为 $r(\sin\theta,-\cos\theta)$，辅助场密度正比于
$$
       r\exp\{n\Phi(r)+(Hr/\beta)\cos\theta\}\,dr\,d\theta,\qquad
       \Phi(r)=\log I_0(r)-r^2/(2\beta).
$$
令 $p=I_1/I_0,\ q=I_2/I_0$。$p(r)/r$ 在正轴严格递减，导数严格负。事实上由指数级数，$p(r)/r$ 是用 $(r^2/4)^j/(j!)^2$ 为权的 $1/(2j+2)$ 平均，对 $\log r$ 的导数即该数列与 $2j$ 的协方差。所以从 $1/2$ 降到零，$\Phi$ 有唯一的严格二次最大点 $r_0>0$，取 $m=p(r_0)=r_0/\beta$，$\kappa=q(r_0)/m$。$q(r_0)>0$ 由展开同理。

$\sqrt n(r-r_0)$ 各固定阶矩有界，$\sqrt{Hm}\,\theta$ 的所有固定矩收敛到标准高斯，角取 $[-\pi,\pi]$。确实在 $[r_0/2,2r_0]$ 中以 $n\Phi(r_0)+Hm$ 为基准，指数差至多
$$
             -c n(r-r_0)^2+C H|r-r_0|-c H\theta^2.
$$
放缩后可积支配，点态展开即独立高斯极限。其余径向部分由严格最大点和 $\log I_0(r)\le r$ 控制，为指数小量。

在给定场下用各点独立性，任意固定 $L^p$ 中三个平均各离相应均值 $O_p(n^{-1/2})$，均值依次为
$$
        p(r)\sin\theta,\qquad -p(r)\cos\theta,\qquad
           \tfrac12(1+q(r)\cos(2\theta)).
$$
用 $H=o(\sqrt n)$，按正弦余弦展开即得 (1)，另有 $H(\bar x+m)-M_0^2/2\to0$ 在 $L^2$。由各点对称性取协方差得 $c_i,d_i$ 的结论。
