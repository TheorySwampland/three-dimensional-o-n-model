# 固定半径的高自旋余项由应力整塔定标

**研究推导，待复核。** 沿用[两枚标记](matrix.md)的 $E,X,F_X,B_l$。取 $0<r<1$ 固定，对每个 $l$ 仍只用 $X^t=(-1)^l X$ 的部分。把三种断开乘积全扣去，记为
$$
 \begin{aligned}
  D_X(r,u)&=(\operatorname{tr}X)^2
         +(4r)^6\|X\|^2\{(1+r^2-2ru)^{-6}
                                  +(-1)^l (1+r^2+2ru)^{-6}\},\\
 \widetilde B_l(X;r)&=\frac{2l+1}2\int_{-1}^1
                       P_l(u)\{F_X(r,u)-D_X(r,u)\}\,du .
 \end{aligned}
$$
令 $h_j=\binom{2j}j/4^j$，
$$
       \xi=\frac{1-r^2}{1+r^2},\qquad
       H(x)=\sum_{m\ge0}\frac{(5/2)_m^2}{m!(5)_m}x^m ,
$$
$(b)_m$ 为上升阶乘。则高自旋有如下严格正的主项，
$$
 \boxed{\quad
   \lim_{l\to\infty}
       \frac{h_l\,\widetilde B_l(X;r)}{l^4 r^l}
         =\frac{54}{\pi^2 C_T}
                    \frac{r^6 H(\xi^2)}{(1-r^2)^{1/2}(1+r^2)^5}
                                                    \|X\|^2 .
       \quad}                                                       \tag{1}
$$
偶序列在对称张量空间取极限，奇序列在反对称张量空间取极限。固定场内对单位矩阵及 $r$ 的任意紧子区间一致。特别，$h_l\sim(\pi l)^{-1/2}$，扣除断开项后的各个充分高自旋，在该半径的**全部能量指数和**上都严格正定。这里不用 $\mathcal C(A,A,W)=0$ 或驻定弧。也未得到对每个能量的非负性。

## 单端在心的极端角频率

写 $A_i$ 为实正交基。取交叉道的带标号核
$$
       K_{ik;jh}(z)=
            \langle A_i(\infty)A_k(e) A_h(z) A_j(0)\rangle
              =\sum_{\lambda,j'} c_{\lambda,j'}^{ik;jh}
                   |z|^{\lambda-6} P_{j'}(e\cdot z/|z|).
$$
此处 $j'$ 为自旋。系数是双点准备的内积，故任意固定 $0<p<1$ 时按 $p^\lambda$ 绝对可和，用 Cauchy 即可。将 $z$ 的轴向和横向半径合为一个复坐标，把复共轭变量当作独立坐标。在这两个坐标取 $\alpha^2,\beta^2$ 时，除去 $|z|^{-6}$ 后的每个角项成为
$$
          \sum_{a=0}^{j'}
            h_a h_{j'-a}\,\alpha^{\lambda-j'+2a}
                              \beta^{\lambda+j'-2a}.                \tag{2}
$$
由 $(1-2ux+x^2)^{-1/2}$ 的生成式可直接核对。角权之和为一。

除真空外，$\lambda-j'\ge1$。事实上所有非真空标量能量严格大于一，自旋初级用[酉界](../stress/radial.md#截能生成元)，而升一级最多加一自旋。等号只有[唯一应力](conserved.md)及其每级总对称无迹的后裔。内部角流因两色的单独反射不出现。故 (2) 中 $\alpha$ 的严格一次项只来自 $a=0,\ j'=m+2,\ \lambda=m+3$，且
$$
       h_{m+2}\,c_{m+3,m+2}^{ik;jh}
        =\frac{81}{256\pi^2 C_T}
            \frac{(5/2)_m^2}{m!(5)_m}\,\delta_{ik}\delta_{jh}.
                                                                    \tag{3}
$$

给出 (3) 的定标。取非零复向量 $N$ 满足 $N\cdot N=0$，写 $T(N,N)=N_iN_jT_{ij}$。按[截带生成元](../stress/radial.md#截能生成元)，与[沿一条复轴的升带](../stress/anomaly.md#只沿一个复坐标升带)相同，
$$
      \|(N\cdot P)^m T(N,N)\|^2
              =2^m m!(5)_m\,C_T\,(\bar N\cdot N)^{m+2}.
$$
确实 $\bar N\cdot K$ 对第 $m$ 级的降阶系数是 $2\bar N\cdot N\,m(5+m-1)$，由交换式归纳。另一方面[应力三点](angular.md#二次球谐正好检出所有边缘标量)在 $y=tN$ 增加平移时，
$$
      \langle A_i(\infty) A_k(e) T(N,N)(y)\rangle
           =-\frac9{8\pi}\delta_{ik}
                      (N\cdot e)^2(1-2tN\cdot e)^{-5/2} .
$$
这里只取零点 Taylor 系数。故同上述后裔的配对为 $-9/(8\pi)$ 乘 $\delta_{ik}2^m(5/2)_m (N\cdot e)^{m+2}$。完全对称无迹的单位轴幂在两方向的内积为 $P_j(u)/(2^j h_j)$，由最高系数读出。相乘、除以范数定标，再取该角因子，得到 (3)。真应力的全部同扭度后裔均已计入。

## 复角的两个边界点

记 $w=e^{\mathrm i\theta}$，$u=(w+w^{-1})/2$，$\rho_\pm=r w^{\pm1}$。由[双点径向展开](matrix.md#两枚标记在每个固定自旋的高层配对)，$F_X(r,u)$ 在环 $r<|w|<1/r$ 全纯。确实 (2) 的 Legendre 展开给 $|P_j(u)|\le\max(|w|,|1/w|)^j$，而 $j\le\lambda$。在交叉道取
$$
             \alpha=\frac{1-\rho_+}{1+\rho_+},\qquad
             \beta =\frac{1-\rho_-}{1+\rho_-}.
$$
这就是[中心对称变量](paired.md#中心对称变量)中 $1-z$ 的两份平方根。变换将 $-rn,rn,e,-e$ 依次送到 $0,z,1,\infty$，改用 $1-z$ 时顺序再换成 $1,1-z,0,\infty$。因此
$$
 \begin{split}
      F_X(r,u)=\frac{(4r)^6}{((1-\rho_+)(1-\rho_-))^6}
         \sum_{i,j,k,h}X_{ij}X_{kh}
              \sum_{\lambda,j'} c_{\lambda,j'}^{ik;jh}
                          \,(\text{式 (2)}) .
 \end{split}                                                        \tag{4}
$$
在 $|w|=1$ 且角度邻近零时，由共形换图得到此式。对 $\operatorname{Re}w>0$ 在环内有 $|\alpha|,|\beta|<1$，$\alpha,\beta$ 的实部也为正，因此级数绝对局部一致，幂取右半面支，按解析延拓给出 (4)。当 $w\to1/r$，$\alpha\to0,\ \beta\to\xi$。减真空项再除以 $\alpha$ 的和在该点连续。因为非真空的最小次数至少一，取 $|\alpha|,|\beta|\le p<1$ 可以 $p^{2\lambda-1}$ 支配。故即使 $\lambda-j'$ 在一以上无统一间隙，也只留下 (3) 的系列。

写 $G=F_X-D_X$，则在环内趋近 $w=1/r$ 时有
$$
   G(w)=\frac{C(r)\|X\|^2+o(1)}{(1-rw)^5},\qquad
   C(r)=\frac{(4r)^6}{(1-r^2)^6}
                     \frac{81}{512\pi^2 C_T}\,\xi^5 H(\xi^2).
                                                                    \tag{5}
$$
其中真空项是 $D_X$ 中 $(1+r^2-2ru)^{-6}$ 对应的一项，另两项在此有界。$\alpha/(1-rw)\to1/2$，这给出分母 $512$。在 $w=-1/r$，按 $G(-w)=(-1)^l G(w)$ 有对应主项。

要在整个外圆上控制余项，还须处理 $\operatorname{Re}w=0$ 附近。对 $w$ 避开负实轴，在交叉道改用**两点中心对称**的径向展开，对应的变量为
$$
              q_\pm^2=\left(\frac{1-\sqrt{\rho_\pm}}
                                   {1+\sqrt{\rho_\pm}}\right)^2 .
$$
确实 $(1-\rho_\pm)^2/(1+\rho_\pm)^2=4q_\pm^2/(1+q_\pm^2)^2$。将 (4) 中 $c$ 改为这份交叉道的 $b$，式 (2) 改用 $q_+,q_-$，外因子不变。取平方根主支后 $|q_\pm|<1$，在环内实部为正，所以从单位圆的小弧解析延拓给出同一函数。在外圆避开 $w=\pm1/r$ 的紧弧上，$q_\pm$ 模一致小于一且都非零，局部幂支与级数给一致上界。以上所有估计在 $r$ 的紧子区间可一致进行。

## 从 Laurent 系数转回 Legendre 系数

令 $a_j=[w^j]G(w)$。按 $X$ 的奇偶性取相应的 $j\to\infty$，则
$$
                      a_j=\{C(r)\|X\|^2/12+o(1)\}\,j^4 r^j .       \tag{6}
$$
确实先减掉 (5) 的两个主部，按半径 $(1-1/j)/r$ 的圆取 Laurent 系数。两端任一小弧上的余项绝对积分至多为任意小常数乘 $O(j^4)$，由
$\int_{-\pi}^{\pi}|1-(1-1/j)e^{\mathrm i\theta}|^{-5}d\theta=O(j^4)$。余下固定弧有界。两主部的系数同号相加，正好给 $2\binom{j+4}4 C(r)\|X\|^2 r^j$。这证明 (6)，无须对边界作多阶微分。

对 $l\ge1$ 设 $T_j(\cos\theta)=\cos(j\theta)$ 为 Chebyshev 多项式，写
$$
             d_{l,m}=(2l+1)\int_{-1}^1P_l(u)T_{l+2m}(u)\,du ,
          \qquad
             \widetilde B_l(X;r)=\sum_{m\ge0}d_{l,m} a_{l+2m}.
$$
因 $G(w)=G(w^{-1})$ 且在单位圆附近全纯，按余弦级数积分即得。由 Cauchy，$|d_{l,m}|\le2\sqrt{2l+1}$，故 $|h_l d_{l,m}|\le C$。再在同一公式中把 $G$ 换成 $P_{l+2n}$，由 Legendre 的 Laurent 展开得
$$
                 \sum_{m=0}^n d_{l,m} h_{n-m}h_{l+n+m}
                                       =\mathbf1_{n=0}.
$$
因 $h_{l+k}/h_l\to1$ 对固定 $k$ 成立，逐项归纳给
$$
             \lim_{l\to\infty}h_l d_{l,m}
                               =[x^m]\,(1-x)^{1/2}.
$$
这是 $\sum h_j x^j=(1-x)^{-1/2}$ 的倒数。代 (6)，$C(1+2m)^4 r^{2m}$ 支配，故 (1) 左侧等于
$$
                        C(r)\|X\|^2\sqrt{1-r^2}/12 .
$$
化简即为 (1)。特别在 $\mathcal C(A,A,W)=0$ 时，这给[四点和式](sign.md)中每个固定半径的高自旋严格偏差，仍未给全部半径、所有低自旋及正负项合并后的余量。
