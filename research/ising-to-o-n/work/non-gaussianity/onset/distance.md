# 真半空间的伸缩指数误差与对数间隙

**研究推导，待复核。** 改进[用远半空间作预测](../slow/half.md)的间隙。沿法向消去阶数与样本数相当的矩，同时把插值权的绝对值和限制在固定常数。于是前缀和探针都可在看完后再挑选，三次对数间隙即可付清任意固定多项式代价。二阶矩不用 W。

## 结论

三维零场最近邻单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取[该温度的周期热力学极限](../../continuity/sphere.md)。令 $X=\sqrt2s^1$，非负窗 $f$ 支在 $Q_s$，$s\ge1$，原方差 $\mathbb E X_f^2=1$。$L\ge4s$，$\mathcal H_L$ 为 $x_1\ge L$ 的全部真自旋。对固定 $\epsilon>0$、$p\ge1$ 有
$$
    \boxed{\quad
        \mathbb E\left(\left|\mathbb E[X_f^2\mid\mathcal H_L]-1\right|
                           -\epsilon\right)_+^p
                        \le C\exp[-c(L/s)^{1/3}] .
       \quad}                                                       \tag{1}
$$
常数与 $L,s,f$ 无关。还可将 $X_f^2,1$ 改成 $\cos(uX_f),e^{-u^2/2}$，允许 $|u|\le M$，但须原窗的 $1-\mathbb E X_f^4/3$ 小于依赖 $M,\epsilon$ 的充分小正常数。

用[留侧的完整桥及任意前缀](../slow/half.md#改动一侧的完整路径)的读法，扣去一批规定桥的时间后，令 $q$ 为余下的平方半径，余图期望 $\langle\cdot\rangle_q$ 含实际半径。若各桥都在 $x_1>L$ 的开侧，对于归一化总权为一的端窗所给的未归一桥测度 $\Pi$，有
$$
      \int_{\rm 留侧}
         (|\langle X_f^2\rangle_q-1|-\epsilon)_+^p\,d\Pi
                             \le C\exp[-c(L/s)^{1/3}].              \tag{2}
$$
允许任意固定条数的桥。若沿所用窗表原窗亏损一致趋零，则对每个固定磁阶 $d$ 有
$$
      \Pi\{\text{留侧},\
               |\langle X_f^d\rangle_q-\mathbb E Z^d|>\epsilon\}
                          \le C_{d,\epsilon}\exp[-c_{d,\epsilon}(L/s)^{1/3}]
                                                                     \tag{3}
$$
于原窗亏损足够小时成立，$Z$ 为标准实高斯。特别，在 W 下适用于任意格距趋零的固定非负光滑磁窗，按各自方差计。

如有至多 $R^a$ 种窗、方向及切口位置，且只在原质量至少 $R^{-a}$ 的路径筛选中工作，则对任意 $b>0$，取
$$
                     L/s\ge C_{a,b,d,\epsilon}\log^3(2+R)
                                                                     \tag{4}
$$
就能将存在任一不合格的留侧入步前缀的条件概率压至 $O(R^{-b})$。各窗可以用不同前缀，包括在看完整条路径以后选择。这里与 (2)、(3) 一样，二阶用原方差一，其余阶用原窗的小亏损。

## 稀疏表的二阶经验平均

取有限图上任意 $k$ 枚非负窗，写 $X_i=X_{f_i}$，$G_{ij}=\langle X_iX_j\rangle$。取
$$
            G_{ii}=1,\qquad \max_i\sum_{j\ne i}\sqrt{G_{ij}}\le\delta
$$
且 $\delta$ 充分小。对每个 $\epsilon>0$，只要 $\delta\le c_\epsilon$，就有
$$
          \Pr\left\{\left|k^{-1}\sum X_i^2-1\right|>\epsilon\right\}
                                          \le C_\epsilon e^{-c_\epsilon k}.
                                                                     \tag{5}
$$
不妨 $0<\epsilon<1$。上尾用独立标准实高斯 $g_i$。取小的 $\lambda>0$，由真实磁矩展开非负和单窗次高斯上界，
$$
 \begin{aligned}
  \left\langle e^{\lambda\sum X_i^2}\right\rangle
      &\le\mathbb E_g\left\langle e^{\sqrt{2\lambda}\sum |g_i|X_i}\right\rangle
       \le\mathbb E_g e^{\lambda(1+\delta^2)\sum g_i^2}\\
      &\le \exp\{k\lambda(1+\delta^2+C\lambda)\}.
 \end{aligned}
$$
先取 $\delta$ 再取 $\lambda$ 即可作指数估计。

下尾先取同一小盘上的对数。对任意实表 $|h_i|\le1$，有统一的
$$
       \log\left\langle e^{z\sum h_i X_i}\right\rangle
                   =\tfrac12 z^2 h^{\mathsf T}Gh+O(k|z|^4)
                           \qquad (|z|\le c).                       \tag{6}
$$
确实对 $0\le h_i\le1$，取 $q'=h/\sqrt2$，左端配分为[同号源](../slow/array.md#稀疏表在零源的矩阵)的 $P(z^2 q';q')$。其负对数 Hessian 在正源为零时逐项开方，非对角行和由[四标签式 (2)](../slow/sample.md#小相关与小亏损的联合使用)至多 $2\delta+\delta^2$，对角至多 $1+\delta^2$。故[实稳定微分界 (4)、(5)](../slow/array.md#实稳定多项式的一项微分界)给出固定的零点间隙，根参数和至多 $Ck$。展开对数，$z^{2l}$ 系数绝对值至多 $C^l k$，由[齐次多项式的延拓](../slow/array.md#从一条实线到复多盘)放开 $h$ 的符号只需改大 $C$。这就证明 (6)，未用单窗的四阶小量。

固定 $0<r<1/4$，用 $\Pr(h_i=\pm1)=r/2$，其余取零，各点独立。在 (6) 中取 $z=\mathrm i v$ 并平均，得
$$
 \begin{aligned}
  \left\langle\prod_{i=1}^k(1-r+r\cos(vX_i))\right\rangle
     &\le (1-r+r e^{-(1-\delta^2)v^2/2})^k e^{Ckv^4}\\
     &\le e^{-kr(1-\delta^2)v^2/2+C'kv^4}.
 \end{aligned}
$$
另一方面，$\log(1-r+r\cos u)\ge-(1+Cr)r u^2/2$，由 $\log(1-x)\ge-x/(1-x)$ 即可。若平方均值小于 $1-\epsilon$，乘积至少 $e^{-k(1-\epsilon)(1+Cr)rv^2/2}$。先使 $\delta^2+Cr\le\epsilon/2$ 再取小的固定 $v$ 得 (5)。

若各窗亏损也充分小，将 (5) 改成对 $\cos(u X_i)-e^{-u^2/2}$ 的同一估计。确实由[中心化特征函数 (3)](../slow/sample.md#中心化特征函数的乘积)，任意子表的中心化乘积均值至多 $\eta^{|J|}$，$\eta>0$ 预先取得充分小。记各项为 $D_i$，则 $\mathbb E\prod_i(1+tD_i)\le(1+|t|\eta)^k$。对 $|t|\le1/4$ 用 $\log(1+tD_i)\ge tD_i-Ct^2$，取两个符号得双侧指数尾。

## 插值权

取大整数 $n$，令 $D_0=\lceil C_0 n s\rceil$，$D=4nD_0$。取 $n$ 组 **同一组内等距** 的法向位移
$$
   a_j=\frac{n+j}{4n},\qquad
   m_{jl}=D(l+a_j),\qquad 1\le j\le n,\quad -n\le l\le n .
$$
均为整数。对每个 $j$，在节点 $l+a_j$ 插值到零，次数上限 $2n$，Lagrange 权为 $b_{jl}$。对于 $1/4\le a=a_j\le1/2$，
$$
   |b_{jl}|=\frac{a\prod_{h=1}^n(h^2-a^2)}
                      {|l+a|(n+l)!(n-l)!}
                       \le\frac{C}{1+|l|}.
$$
取奇数 $m$ 满足 $n/4\le m\le n/2$。令
$$
         P(x)=\left(\frac{\sin(m\arcsin(x/(n+1)))}
                                      {m x/(n+1)}\right)^2.
$$
奇倍角公式给次数不超过 $n$ 的多项式，$P(0)=1$，在 $|x|\le n+1$ 内 $|P(x)|\le C/(1+x^2)$。故权 $b_{jl}P(l+a_j)$ 仍对次数至多 $n$ 的多项式精确。写
$$
      w_{jl}=n^{-1}b_{jl}P(l+a_j),\qquad
      |w_{jl}|\le C n^{-1}(1+|l|)^{-3},\qquad
      \sum_{jl} w_{jl}m_{jl}^h=\mathbf1_{h=0}
                                   \quad(0\le h\le n).             \tag{7}
$$

## 同时使用两侧的平移

取 $U=X_f^2-1$ 或前述 $U=\cos(uX_f)-e^{-u^2/2}$，$\tau_m$ 表沿 $-e_1$ 平移 $m$ 格。置 $V=\sum_{jl}w_{jl}\tau_{m_{jl}}U$。固定 $l$ 用 $j$ 作表。由[真轴稀疏性](../slow/half.md#稀疏性)，$G_{ij}\le C s/(D_0|i-j|)$，故 $\sum_{i\ne j}\sqrt{G_{ij}}\le C/\sqrt{C_0}$ 对每一列成立。选 $C_0$ 充分大。对任一组的任意预定子表 $J$，
$$
            \Pr\left\{\left|\sum_{j\in J}\tau_{m_{jl}}U\right|
                                            >\epsilon' n\right\}
                            \le C_{\epsilon'} e^{-c_{\epsilon'} n} .
$$
在 $|J|\ge\epsilon'n/8$ 时用 (5) 或余弦版。更小的表只需在平方项的上尾用高斯积分界。借助权的正负部分的水平集，每组至多 $2n+2$ 个不同的子表就足以把组内任意给定系数的和压在 $\epsilon'n$ 乘最大系数模的两倍以内。对 $l$ 求并并取 $\epsilon'$ 小于 $\epsilon$ 的充分小倍数，由 (7) 有
$$
                 \Pr\{|V|>\epsilon/4\}\le C e^{-c n}.
$$
且 $V$ 每固定阶范数有界，由权的绝对值和及单窗次高斯性即得。

取 $n\asymp_{C_0}(L/s)^{1/3}$ 使 $M_*=\max |m_{jl}|\le(L-s)/8$。有界尺度比由单窗矩直接处理。由[整层正转移](../../continuity/prediction.md#结论)，
$$
    \left\|\mathbb E[U-V\mid\mathcal H_L]\right\|_2
      \le\|U\|_2 \sup_{E\ge0} e^{-(L-s)E}
                 \left|1-\sum w_{jl}e^{-m_{jl}E}\right|
            \le C e^{-c n}.
$$
允许 $m_{jl}$ 为负，因为各移位项都作用为正转移的 $L-s+m_{jl}$ 次幂。末步用 (7) 消矩及 Taylor 余项，剩下
$$
             C e^{-(L-s-M_*)E}
                        \frac{(M_* E)^{n+1}}{(n+1)!}
                  \le C\left(\frac{M_*}{L-s-M_*}\right)^{n+1}.
$$
对更高固定范数用有界矩及插值。$V$ 的尾部用条件 Jensen，得到 (1)。固定所有几何量后可先在充分大偶周期上把两张对面都放进条件，用镜像平方及固定阶矩收敛取得相同界，步骤见[单向平移](../slow/half.md#只沿一轴消矩)。

## 用于真实前缀

由[留侧桥的反射平方](../slow/half.md#改动一侧的完整路径)，完整桥将真镜面重加权的二阶范数有固定上界。用 (1) 的 $2p$ 次幂和 Cauchy 就有 (2)，同样适用于余弦。由[有限频率判别](../slow/sample.md#在远半空间的实际几何)得 (3)。特别对 $d=4$，由于所有余图在非负窗上仍有单轴次高斯矩上界，高斯性的判别无需任何格距速度。

由[任意前缀的最后一步](../slow/half.md#任意选择前缀和探针)，在入步前截断，只须删去最后一条入边，把此前的整步列当作完整桥。余段总质量由常数控制。对各入点和探针求并，除以筛选质量至多再付固定幂。选 (4) 的常数足够大即可。这一结论不要求同一张图同时给出不同尺度的异常。尚未将间隙换成固定倍数，也没有处理已走段从各面绕住探针的几何。
