# 两处四荷接触在双弱端桥下的可积上界

**研究推导，待复核。** 沿用[两臂外逃估计](escape.md#结论)的三维最近邻零场球面、$N=3,4$、偶周期磁化率端点、W 以及 $r\ll t\ll s$ 条件。尤其 $s g_s/(r g_r)\to1$，$c_t/c_r$ 有正下界。先取热力学极限。记号依[角图预测](../reconnect/angular.md#结论)，取 $W=\sqrt{g_t}h_s$，$P_i=\sqrt{g_t}\tau_i h_r$，$p_i=\sqrt{g_t}\tau_i h_{\eta t}$，$\eta>0$ 是先固定的小二进数。两真根 $i,j$ 在 $t$ 级固定盒内，$d=|i-j|_\infty$，$\theta=d/t$，$\mathbf S=\sqrt2\,s$。以下所有路径都用同图的指定配对，包含真实时间及余图权。

## 结论

用 $\mathcal T_{ij}$ 表下列指定表中任一份的总质量。两根各有四枚腿，先接 $iW,jW,ij,iP_i,jP_j$，两枚 $W$ 的身份可交换，余下三种可能为
$$
      (ip_i,jp_j),\quad(ip_j,jp_i),\quad(ij,p_i p_j).
$$
取 $K$ 为充分大的固定常数，$d\ge Kr$。则
$$
 \boxed{\qquad
    \frac{\mathcal T_{ij}}{K_4(t)}\ \lesssim\
       \begin{cases}
         \theta^{-3/2}\eta^{3/2}, & d\le\eta t/100,\\[2pt]
         \theta^{-1}, & d\ge100\eta t .
       \end{cases}                                                  \qquad} \tag{1}
$$
第一行对应的两位置体积平均合计 $O(\eta^3)$。常数一致于先固定 $\eta$ 的格距上极限。

## 偶数背景及两枚外腿

固定零方向
$$
       e=(e_1+\mathrm i e_2)/\sqrt2,\qquad
       w=(e_1+\mathrm i e_3)/\sqrt2 .
$$
以下所用方向均为 $(e_1+\mathrm i v)/\sqrt2$，$v$ 是与 $e_1$ 正交的实单位向量。所有内积都用双线性约定，故为非负实数。用 $M$ 表取原图期望，取任意偶数个这种标签为背景 $H$，$M(H)>0$。对非负窗的同类腿 $a,b,c,d'$，有
$$
 \begin{aligned}
 M(Habcd') M(H) \lesssim{}&
        M(Hab)M(Hcd')+M(Hac)M(Hbd')\\
        &+M(Had')M(Hbc).                                         \tag{2}
 \end{aligned}
$$

说明一般的取系数方法。按[同纵轴稳定性](../insert/phase.md#同一纵轴和多种横向零向量)，
$M(H\exp(z\sum x_i a_i))/M(H)$ 在 $\Re z>0$ 无零点，其中 $x_i>0$，$a_i$ 是有限组这种腿。它是偶的指数型整函数，故按 Hadamard 分解为 $\prod(1+b_j z^2)$，$b_j\ge0$。于是对 $2n$ 根有编号腿，
$$
      \frac{M(Ha_1\cdots a_{2n})}{M(H)}
             \le \frac1{n!\prod x_i}
                     \left(\frac{M(H(\sum x_i a_i)^2)}{2M(H)}\right)^n .
                                                                    \tag{3}
$$
实配对非负允许单独取混合项。为得 (2)，把四根腿分别改为 $(1+x_i z a_i)$ 因子，即先将每根截为至多一次。截取可用单变量稳定多项式的倒数多项式求导再倒回，整函数沿稳定逼近取极限。这样二阶中没有自身项。
令 $\prod x_i=1$，使三对互补的两项各自相等，例如 $x_1x_2 M(Ha_1a_2)=x_3x_4 M(Ha_3a_4)$。三对乘积 $x_1 x_j$ 可任取，故能同时做到；有零项时对二阶的系数先作任意小正放大，最后取极限。代入 (3) 即得 (2)。

记 $z_i=e\cdot\mathbf S_i$，
$$
 H_m=z_i^m\bar z_j^m,\qquad
 h_m(a,b)=M(H_m ab)/M(H_m),\qquad 0\le m\le4,
$$
另写 $u_0(d)=1$。两点间的[分离投影](completion.md#结论)及[四荷投影](doublefusion.md)给 $M(H_m)\asymp u_m(d)^2$。对所有 $1\le m\le4$ 和本页任一外腿 $a$，先证
$$
    M(H_{m-1}z_i a)+M(H_{m-1}\bar z_j a)
                    \lesssim u_m(d)u_{m-1}(d)\sqrt{\theta}.          \tag{4}
$$
将 (2) 用于 $H_{m-1}$，另四枚为 $z_i,\bar z_j,a,b$，由 (4) 可归纳得到
$$
     h_m(a,b)\lesssim h_0(a,b)+\theta .                            \tag{5}
$$
由于两点高荷单位可极小，(2) 用到的一根同点腿都保留其原来的方向。

## 单腿估计

取 $d$ 为单位，必要时用相差至多二倍的二进半径。由[共同纪录](../radiallaw/bound.md)、磁振幅匹配和区间 $c$ 比的上下界，
$$
       g_t/g_d\asymp d/t,\qquad K_4(d)/K_4(t)\asymp(t/d)^4 .
$$
这些比较对 $r$ 与 $t$ 间的任意子段也成立。先看 $a=P_i$ 或 $P_j$，或者 $d\ge100\eta t$ 时的 $p_i,p_j$。把窗换成 $d$ 单位的 $\sqrt{g_d} h$，在恢复时给出 $\sqrt{g_t/g_d}$。若窗尺度与 $d$ 之比趋零，按[小窗标签的分离上界](../reconnect/clusterword.md#小窗标签的分离上界)即可。外腿若不用 $e,\bar e$ 平面方向，只有投到该平面的部分可能接上，其系数有界；同号小窗可用[同号版本](../reconnect/angular.md#异胞的两次标记)。窗中心在没有根的一端时，也可直接按分离普通腿积分。若两尺度之比有正下界，由支撑在 $(8,9)^3$ 及 $K\ge100$，各普通腿和两真根互离，故用[普通腿的分离上界](completion.md#结论)即可。

剩下 $W$ 及 $d\le\eta t/100$ 时的 $p_i,p_j$。设其尺度为 $b$，用 $\sqrt{g_d}h_b$。若 $b/d$ 固定有界，仍用分离普通腿。若 $b/d\to\infty$，局部词 $H_{m-1}z_i$ 或 $H_{m-1}\bar z_j$ 在距两根固定倍 $d$ 的六面反射范数至多 $C u_m(d)u_{m-1}(d)$，由分离上界用于四枚真根。局部词均值为零，故[六面传播](../../continuity/prediction.md#结论)到外窗前的镜面再得因子 $C\sqrt{d/b}$。$\sqrt{g_d}h_b$ 的普通范数至多 $C\sqrt{g_d/g_b}\lesssim\sqrt{b/d}$，两因子相消。恢复 $t$ 单位即得 (4)。

## 六枚腿的方向和单位

在 $H_4$ 上，$P_i$ 取 $\bar e$，$P_j$ 取 $e$，两枚 $W$ 都取 $w$。若 $d\ge100\eta t$，两枚 $p$ 分别取 $w,\bar w$。此时 (5) 右端均为 $O(\theta)$。确实两枚 $W$ 不能相接；$W$ 与任一 $p$ 或 $P$ 的二点至多 $C\eta$ 或 $Cr/t$，由两中心距离在 $s$ 级且普通窗权非负。其余二点由 Cauchy 及各自的普通方差 $O(\eta)$ 或 $O(r/t)$ 即得。取 (3) 各个 $x_i=\theta^{-1/2}$，得到上界 $C K_4(d)\theta^3$。三种指定表中每项的内积乘积均至少为固定正常数。这给 (1) 第二行。

若 $d\le\eta t/100$，令 $\lambda=\sqrt{\theta/\eta}$。两枚 $p$ 分别取
$$
 \frac{e_1+\mathrm i(\cos\omega\, e_3\pm\sin\omega\, e_2)}{\sqrt2},
                 \qquad \sin^2\omega=\lambda .
$$
它们彼此内积为 $\lambda$，与 $w$ 的内积至多 $\lambda$，与两真根的内积均有正下界。在 (3) 取两枚 $p$ 的单位 $x_i^{-1}=\sqrt\eta$，其它四枚取 $\sqrt\theta$。由 (5)，任意二阶项均由两单位之积控制。这里只须注意 $W$ 与 $p$ 的直接收缩多出角度因子，至多 $C\lambda\eta=C\sqrt{\eta\theta}$。故六腿总矩至多为 $C K_4(d)\theta^2\eta$。取回指定接法时至多付 $C/\lambda$，只有 $p_i,p_j$ 互配时需要这项。得到
$$
        \mathcal T_{ij}\lesssim K_4(d)\theta^{3/2}\eta^{3/2},
$$
即 (1) 首行。若把两枚 $p$ 的方向固定到同一 $w$，会读不到它们直接互接的项。

## 去一对腿或交换两根小窗

(1) 中的 $iP_i,jP_j$ 可改为 $iP_j,jP_i$，也可改成 $ij,P_iP_j$。第一种把两枚 $P$ 的符号交换，第二种保持原判据。所有可能出现的内积仍有同样下界。两枚 $W$ 也可同时换为[参考外窗](retreat.md#目标与缺口) $f$ 或给定的两枚这种窗，常数可依赖固定的 $D$。因为 $f$ 在 $t$ 单位与两根有正间隙，(4) 用相同的单腿论证。二阶的直接收缩仍可按 $C_D r/t$ 或 $C_D\eta$ 上控。

对上述每一种小窗接法，再将三种 $p$ 接法换成单独的一根 $ij$，即删去两枚 $p$，仍有
$$
          \frac{\mathcal T^{\,0}_{ij}}{K_4(t)}
                                      \lesssim \theta^{-2},
                    \qquad d\ge Kr .                               \tag{6}
$$
确实 (5) 中剩下的四根都用单位 $\sqrt\theta$，此时没有关于 $\eta t$ 的间隙限制。(3) 给 $C K_4(d)\theta^2$，即为所求。
