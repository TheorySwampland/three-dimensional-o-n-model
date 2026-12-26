# 两端分别选择切口，真角半周商只付二荷接线的平方

**条件定理，研究推导待复核。** 在三维临界自由 XY 假设[标准柱曲率界](../../os/vector/twist.md)。另取 $d>0$ 使
$$
              \tau_2(Q_s,Q_R^c)\le C_d (s/R)^d
                                 \quad(R\ge32s,\ s\ge1),           \tag{1}
$$
即[二荷接线](even.md)的一个一致指数。本页也允许只在所用半径范围有这个界。它与原格点对的二荷指数是两种输入。举例说，[一荷小接线](../smoothing/pin.md)及[二端比值](../../os/terminal.md#两个应用)给 $d=1+2\epsilon$。若 (1) 另有更强的指数，以下一直保留到熵中的双倍。

取 $X=s_{Q_s}$、$Y=s_{Q_R^c}$，完整角表；$\rho=s/R\le1/32$。令 $q$ 为两份真实边缘的乘积，$k$ 为联合律对 $q$ 的密度。下标 $\rm e$ 表在 $X$ 端平均整体反号，$[X]$ 是相应的商记录。则
$$
 \boxed{\qquad
       I([X]:Y)=\int k_{\rm e}\log k_{\rm e}\,dq
                    \le C_d\rho^{2d}\log^2(2/\rho),\qquad
       \|k_{\rm e}-1\|_{L^p(q)}
                    \le C_{d,p}\rho^d
            \quad(1\le p<4/3).
       \qquad}                                                      \tag{2}
$$
两端可改取任何各自的私有处理，已取商的端处理只读商。允许有限自由子图和任意删弱原格键。

## 两个近端权和中间的变差

先在有限图。取 $r,t$ 满足 $4s\le r$、$t\le R/4$、$t\ge2^{12}r$。删去 $Q_r$ 的穿壁键记作内切，删去 $Q_t$ 的穿壁键记作外切。$u_r$ 为内切对 $X$ 的边缘密度，$v_t$ 为外切对 $Y$ 的边缘密度，都以真实边缘作参考。断言有逐点界
$$
 \boxed{\qquad
           |k_{\rm e}(x,y)-1|
                     \le C_d(r/t)^d u_r(x)v_t(y).
        \qquad}                                                     \tag{3}
$$
还可对未取商的原核直接用
$k(x,y)\le C u_r(x)v_t(y)$，由[两处固定比例删边](period.md)逐次拆开图，所读记录离两道壁都各有正比例空隙。

令 $L,H$ 为 $\partial Q_{4r},\partial Q_{\lfloor t/4\rfloor}$ 上真表。写其联合律 $P$、边缘 $\lambda,\zeta$，令 $\phi$ 为内切对 $L$ 的边缘密度，$\psi$ 为外切对 $H$ 的边缘密度。由同样的固定比例比较，$\phi,\psi\ge c>0$。按真格分隔，给定 $L,H$ 的 $[X],[Y]$ 分别独立生成，条件律各只用 $[L],[H]$，相对本端真实边缘的密度 $f(x,l),g(y,z)$ 满足
$$
          f\le C u_r(x)\phi(l),\qquad g\le C v_t(y)\psi(z).
$$

确实分别在 $(X,L),(H,Y)$ 上作一次删除后两端独立，读商保持上界，四个权各自反号不变。全局反号对称表明两端同时读商的相对密度就是 $k_{\rm e}$。将中间两表也同时读商，所得变差只需控制为
$$
       \int \phi(l)\psi(z)\,
                 |dP_{\rm e}-d\lambda\,d\zeta|
                                  \le C_d(r/t)^d .                    \tag{4}
$$
这是因为 $k_{\rm e}-1$ 等于将 $fg$ 对 (4) 中未取绝对值的概率差积分。

两切都作以后，$L,H$ 的联合律为
$$
                  P^*=\phi\psi\,P/Z,\qquad Z=\int\phi\psi\,dP .
$$
事实上两删边因子在给定 $L,H$ 后分居不同区域，各自的条件均值只分别依赖 $L,H$。由[改接外图 (4)](pairflag.md#改接外图)的变差部分，
$$
       \|P_L^*-\phi\lambda\|_1+\|P_H^*-\psi\zeta\|_1
                                    \le C_d(r/t)^d .
$$
例如首项只比较在已有内切下新增的外切，从 $4r$ 所见的位置到 $t$ 有所需的间隔。一层取整可改变固定倍数。对首项用有界函数 $1/\phi$，得 $|1/Z-1|\le C_d(r/t)^d$。另外 $Z\le C$，可按[两处删边配分](../smoothing/pair.md#反向比较的方向)；或在 $r/t$ 充分小时直接由上式得到，其余情形在 (3) 用 $u_r,v_t\ge c$ 及未取商核的上盖即可。

在实际双切图上用[任意大小半周商 (1)](even.md#用二荷接线控制任意大小真盒的共同反号商)，得
$$
            \|P_{\rm e}^*-P_L^*\otimes P_H^*\|_1\le C_d(r/t)^d .
$$
由于 $\phi,\psi$ 在各自的共同反号下不变，将这三个变差界相加即得 (4)。中间没有将有权变差换成无权变差的幂次插值。

## 自选两处切口

只须处理 $n=\lfloor\log_2(1/\rho)\rfloor$ 充分大。让第 $i$ 个内切取在 $r_i=4s\,2^i$、第 $j$ 个外切在 $t_j=\lfloor R\,2^{-j}/4\rfloor$，$0\le i,j\le n-20$。记 $u_i=u_{r_i}, v_j=v_{t_j}$。由[两色大尾 (4)](pairflag.md#改接外图)及 (1)，有固定 $K$ 使
$$
 \begin{aligned}
        \int_{\{u_i>K\}}(1+u_i)\,dq_X&\le C_d 2^{-2di},\\
        \int_{\{v_j>K\}}(1+v_j)\,dq_Y&\le C_d 2^{-2dj}.
 \end{aligned}                                                      \tag{5}
$$
$q_X,q_Y$ 为两侧真实边缘，前若干尺度直接用总质量二。先在 $X$ 端选 $u_i\le K$ 的最小下标 $I$，再在 $Y$ 端独立按同一规则选 $J$，无这样的下标记为无穷。两者分别只看各自的角表。由 (5) 在 $q$ 下有
$$
             q(I=i,J=j)\le C_d 2^{-2d(i+j)}\qquad(i,j<\infty).
$$

若 $i+j\le n-20$，在这项上由 (3) 得
$$
                  |k_{\rm e}-1|\le C_d 2^{-d(n-i-j)} .              \tag{6}
$$
若 $E=\{I+J>n-20\}$，则
$$
                    \int_E (1+k)\,dq\le C_d n2^{-2dn}.             \tag{7}
$$
为看联合律这一项，只要考虑 $0\le i,j\le n-20$、$i+j=n-20$ 同时有 $I\ge i,J\ge j$。当 $i,j\ge1$ 时用 $k\le C u_{i-1}v_{j-1}$。该事件包含于 $u_{i-1}>K,v_{j-1}>K$，故按 (5) 积分得到 $C_d 2^{-2dn}$。有一项为零时直接用另一真实边缘上的尾。取并得 (7)，因 $E$ 对两侧反号不变，亦可换成 $k_{\rm e}$。

在 (6) 上累加 $|k_{\rm e}-1|^2$ 至多付 $C_d n^2 2^{-2dn}$；对 $p<2$ 则累加至多付 $C_{d,p}2^{-pdn}$。在 (7) 上用[次二阶的密度矩](../entropy/nearly.md)对 $k_{\rm e}$ 的凸平均。若 $\beta=\int_E k_{\rm e}\,dq>0$，用 $k_{\rm e}\mathbf1_E/\beta$ 作密度及 Jensen 得
$$
      \int_E k_{\rm e}\log^+ k_{\rm e}\,dq
                  \le 2\beta\log\frac{\int k_{\rm e}(1+\sqrt{k_{\rm e}})\,dq}
                                          {\beta}
                  \le C_d n^2 2^{-2dn}.
$$

再用 $t\log t-t+1\le(t-1)^2$ 于 (6)，得到 (2) 首项。对 $p<4/3$，选 $p<l<2$ 使 $2(l-p)/(l-1)>p$。将 (7) 和 $\int k_{\rm e}^l dq\le C_l$ 插值，得到 (2) 余项。无限体积下对固定的有限记录取自由极限，再用有限分割上的凸积分上确界即可。

## 完整记录只另须一谐波

写
$$
        k_j(x,y)=\int_0^{2\pi} k(e^{it}x,y)e^{-ijt}\frac{dt}{2\pi}.
$$
在有限图 $k_0>0$，并有
$|k_j/k_0|\le\tau_{|j|}(Q_s,Q_R^c)$，由[相对转角的系数](../locality/orbit.md#有荷二阶空间)。令 $w=2\Re(k_1/k_0)$。$w$ 关于 $x,y$ 的共同旋转不变，关于其中任一侧单独取转角平均为零，且由[一荷小接线](../smoothing/pin.md)
$$
           |w|\le 2\tau_1\le C \rho^\gamma,\qquad \gamma>1/2.
$$
对 $\rho$ 充分小，$(1+w)dq$ 是与原律两边缘相同的正概率。则
$$
       \boxed{\qquad D(kq\Vert(1+w)q)
                 \le C_d\rho^{2d}\log^2(2/\rho) .\qquad}          \tag{8}
$$

事实上先付 $D(k_0q\Vert q)$，由取转角平均及 (2) 可控。再对剩下的 $\int k\log((k/k_0)/(1+w))\,dq$ 用相对熵的平方上界，至多
$$
          \int k_0\frac{|k/k_0-1-w|^2}{1+w}\,dq\le C_d\rho^{2d},
$$
因为 $\tau_{j+1}\le\tau_1\tau_j$，故 $j\ge2$ 的系数总和至多 $C\tau_2$。无限端同样成立，先在原记录上各自平均旋转得到 $k_0$，$k_0=0$ 处将 $w$ 定为零。系数界是相对测度支配，对有限端取极限后仍成立。

尤其若 $A$ 是 $X$ 的任意私有报告，在 $q$ 下仍按相同通道生成报告，则
$$
 \boxed{\quad I(X:Y\mid A)
       \le C_d\rho^{2d}\log^2(2/\rho)
               +2\left\|w-E_q[w\mid A,Y]\right\|_{L^2(q)}^2 .
        \quad}                                                      \tag{9}
$$
记 $z=E_q[w\mid A,Y]$，此时在 $q$ 中包括私有通道。由链式法则，左边至多 $D(kq\Vert (1+z)q)$。减去 (8) 左端后，余项为 $E_{kq}\log((1+w)/(1+z))$。按相对 $(1+w)q$ 的熵变分式，这一项至多为 (8) 左端加
$$
             \log\int\frac{(1+w)^2}{1+z}\,dq
                         \le 2\int |w-z|^2\,dq .
$$
(9) 因此只需在**独立边缘积**下逼近一份一致有界的有号函数，并没有把一谐波本身识别成磁场。
