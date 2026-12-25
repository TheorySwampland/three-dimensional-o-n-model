# 零场绕数的逐温度热响应

三维最近邻单位球面，任意 $N\ge2$，$\beta$ 在有序集内任一紧区间 $J$。取二次幂边长 $L$ 的零场周期盒，$V=L^3$，在固定内部平面读一根格轴上的整数绕数 $W$，见[立方绕数](winding.md)。记 $D=\partial_\beta,\ \mathcal D=\beta D$。下文证明不经温度积分的绕数响应恒等式，依赖[有限尺寸变温](passage.md)。研究推导，待复核。

## 结论

任取固定整数 $k\ge0$、$\epsilon>0$，有
$$
   \boxed{\quad
          D^k\left(\frac{\mathbb E W^2}L\right)
                   =\frac2N D^k\rho+O_\epsilon(L^{-1+\epsilon}).
   \quad}                                                          \tag{1}
$$
还可在实配对图上读取。令 $K$ 是全部普通边副本总数，$\gamma$ 遍历闭圈，$w(\gamma)$ 是该圈在所选轴上的绕数，任意定向后取平方。记 $\kappa_k^w(K)$ 为按 $\sum_\gamma w(\gamma)^2$ 乘权再归一后的第 $k$ 阶累积量，$\kappa_k(K)$ 为不乘权的版本。对 $k\ge1$，
$$
  \boxed{\qquad
      \kappa_k^w(K)-\kappa_k(K)
                       =\mathcal D^k\log\rho+O_\epsilon(L^{-1+\epsilon}).
  \qquad}                                                          \tag{2}
$$
因此[欧拉定向的逐边热响应 (2)](euler.md#定向的核)对全部实际普通边合计以后，其归一量在每个有序温度都有极限。若一个有序分支有有限右端，沿该端点逼近时，(2) 中第一阶的极限对 $\log\beta$ 的积分将趋于负无穷。这里仍未证明排除这种负响应的单侧界。

## 保留所有平面

对任意正场，令 $J_{\alpha\gamma,v}$ 为[总角流](sum.md#结论)，设置
$$
  U=\sum_{\{x,y\}\text{ 近邻}} s_x\cdot s_y,\qquad
  A=\frac1V\sum_{v,\ \alpha<\gamma} J_{\alpha\gamma,v}^2,\qquad
   Z=\frac13\left((N-1)\beta U/V-A\right).
$$
格轴只取三根正向，$\alpha,\gamma$ 取全部内轴。$Z$ 逐构形为内部共同旋转不变量，因为二形式的范数在正交变换下不变。$\mu_h Z$ 是三根格轴平均、所有内部平面求和后的单位体积扭转曲率。每个角流的均值都由空间反演为零。

取[有限尺寸区间](passage.md#穿过有限尺寸区间)的 $h_\pm=L^{-2\pm\theta}$，$\theta>0$ 充分小。在 $h_+$ 先与正场体量比较，任意固定阶温度导数的误差均可取任意负幂，由[体量规则](motion.md#体量与插值规则)。在体量中，场轴与一根横轴的曲率为 $\rho(h_+)$，由[两式 Ward 恒等式](residual.md#两个-ward-恒等式)沿相应格轴取频率到零即可。两根横轴的曲率为零，因在该平面转动势不改变场，非零轴频率处曲率已经为零，且正场连接函数可和。于是由[任意阶变温 (2)](smoothness.md#结论)，
$$
            D^k\mu_{h_+} Z=(N-1)D^k\rho+
                         O_\epsilon(L^{-1+\theta/2+\epsilon}).
$$
在 $[h_-,h_+]$ 上有 $\partial_h D^k\mu_h(U/V)=D^{k+1}M$，$M$ 为当前有限盒纵向均值。对 $A$ 用[过渡区间 (1)](passage.md#穿过有限尺寸区间)第三行。积分得
$$
            D^k\mu_{h_-} Z=(N-1)D^k\rho+
                         O_\epsilon(L^{-1+\theta/2+\epsilon}).        \tag{3}
$$

## 整盒模长的各个标记数

以下直到降回零场，都用 $H=h_- V=L^{1-\theta}$，$\mathbb E=\mu_{h_-}$。写
$$
         B=\left|\frac1V\sum_x s_x\right|^2,\qquad
         a=\mathbb E B,\qquad X=L(B-a).
$$
$X$ 专指中心化模长平方。$a$ 一致离零，且对任意固定整数 $b\ge0$，
$$
 \begin{aligned}
        |D^k a|+|D^k\mathbb E X^b|&\le C_{b,k,\epsilon} L^\epsilon,\\
        |D^k\operatorname{Cov}(Z,X^b)|
                                  &\le C_{b,k,\epsilon} L^{-1+\epsilon}.
 \end{aligned}                                                       \tag{4}
$$
这里及下文 $\theta$ 的上限可先按 $k,\epsilon$ 选取，**与 $b$ 无关**。

先用
$$
                a=M^2+\frac1V\sum_\alpha Q_\alpha(0)
$$
及[过渡区间的估计表 (5)](passage.md#统一标量估计)首行。$k\ge1$ 时 $D^k Q_\alpha(0)$ 是 $\mu_h U/V$ 的 $k-1$ 次温度导数再取两枚同方向零频场微分，除以 $h^2$。由表的归一化至多为 $C L^{2+2\theta+\epsilon}$。$k=0$ 直接用 $1/h$。故得 $a$ 的界。

在齐次场上所有 $X_n$ 的显式均值项为零。因 $W_L$ 只有零频，
$$
       X=-2\sum_{n<L}\sqrt{n/L}\,[X_n]/\sqrt V,
$$
方括号为中心化。二次幂的系数绝对和一致有界。未求温度导数时，$X$ 的各固定阶矩一致有界，见[整盒矩 (1)](round.md#结论)。对至少两枚 $X$ 的累积量作 $k\ge1$ 次温度微分，用一枚 $U$ 再取 $k-1$ 次实际温度导数。因累积量中的常量可去，按上式展开所得为[过渡区间 (1)](passage.md#穿过有限尺寸区间)首行的量乘 $\sqrt V$，统一至多 $C L^\epsilon$。由 $X$ 的一阶累积量恒为零，得到第一行。还可对 $A$ 和任意正数枚 $X$ 作相同计算：两枚角流分属不同组时，由反演各组都为零；只剩第二行所需的完整两角流累积量，用过渡区间 (1) 第二行即可。对于 $U/V$ 与一枚 $X$ 有 $\operatorname{Cov}(U/V,X)=L D a/V$；与至少两枚 $X$ 的累积量则是相应纯 $X$ 累积量的温度微分除以 $V$。所以 (4) 全部成立。为从累积量转为普通矩，只需注意未微分的纯 $X$ 矩有常数界，每个乘积中实际被微分的因子至多 $k$ 个，涉及 $Z$ 的因子只有一个。因此可以在使用过渡区间估计时按 $k$ 预先缩小幂次损失，不用按 $b$ 缩小。

## 从小场降回零场

写 $\Phi(t)=\int e^{t T}d\sigma$ 为单个球面的场配分，令
$$
        g(z,a)=\frac{\Phi(H\sqrt a)}{\Phi(H\sqrt z)},\qquad
        \mathcal N=\mathbb E g(B,a).
$$
全图同时旋转给出
$$
       \mu_0 Z-\mathbb E Z=\frac{\operatorname{Cov}(Z,g(B,a))}{\mathcal N}.
                                                                    \tag{5}
$$
在所有共同旋转不变量上，将 $h_-$ 律按 $g$ 乘权后归一，恰为零场律。下面证明 $\mathcal N$ 一致上下有界离零，并且 (5) 的 $k$ 阶温度导数为 $O_\epsilon(L^{-1+\epsilon})$。

对 $0\le s\le H$ 用 $a_s=\mu_{s/V} B$，$f_s(z)=\partial_s\log\Phi(s\sqrt z)$。由[整盒模长的变场](nodal.md#只改变全图平均的模长权)，$a_s$ 一致离零，且 $|a'_s|\le C L^{-2}$。在 $z$ 离零的固定闭区间，$f_s$ 的任意固定阶 $z$ 导数一致有界。具体地，$(\log\Phi)^{(r)}(v)$ 在 $r\ge2$ 时为 $O_r((1+v)^{-r})$，由单球面倾斜下 $1-T$ 的同阶矩界及累积量公式即可。真空配分比的对数导数为 $\mu_{s/V} f_s(B)$。因此
$$
     |\log\mathcal N|
          \le \int_0^H C\big(|a-a_s|+\mu_{s/V}|B-a_s|\big)ds
                 \le C(H^2/L^2+H/L).
$$
这里在接近零的一端只用 $|f_s|\le1$，因 $a_s$ 离零仍有相应的差界。另有 $X=L(B-a)$ 在 $\mathbb E$ 和 $\mu_0$ 下的任意固定阶矩界，由[整盒矩](round.md#结论)及 $L|a-a_0|\le C$ 得到。

用 $z=a$ 处 Taylor 多项式近似，
$$
     g(B,a)=\sum_{d=0}^{b} t_d(a) X^d+R_b,\qquad
      t_d(a)=\frac{\partial_z^d g(a,a)}{L^d d!}.
$$
$t_0=1$，其余各 $t_d$ 在 $a$ 离零的固定闭区间上连同任意固定阶 $a$ 导数都为 $O_d((H/L)^d)$，常数另依赖导数阶。确实 $\partial_z^d g$ 是 $g$ 乘 $\log\Phi(H\sqrt z)$ 的前 $d$ 阶导数组成的多项式，每项至多 $d$ 个因子。各因子及其固定阶导数均至多 $C H$。沿 $z=a$ 代回后，$g$ 因子恒为一。

为保留实际温度导数，在固定 $B$ 时先估计对 $a$ 的显式导数。对 $u\le k$ 且 $b\ge k$，
$$
        |\partial_a^u R_b|
            \le C_{b,k} L^{2k-(b+1)\theta}
                  (1+g(B,a))(1+|X|^{b+1}).
$$
当 $B\ge a/2$ 时在 Taylor 积分余项中求导，$g$ 在中间点不超过 $1+g(B,a)$，每个导数打在幂或系数上至多付 $C L$，增加到上式的粗幂即可。$B<a/2$ 时 $|X|\ge c L$，直接用 $g$ 和有限项和的导数上界即得。

因此在 $\mathcal N$、$\mathbb E[Zg]$ 及 (5) 的分子中，对温度取至多 $k$ 次导数时可把余项费用压到 $O(L^{-10-4k})$。确实显式 $D^u a$ 由 (4) 控制，导数命中测度时每次至多付 $C V$，$Z$ 及其显式导数也至多 $C V$。余下含 $g$ 的矩切回零场，前述两律下的矩都足够。只需在固定 $\theta$ 后选 $b$ 足够大，且 (4) 已对每个这样的固定 $b$ 可用。

现用 (4) 及 $t_d$ 的各阶导数上界，得
$$
          |D^k\mathcal N|\le C_\epsilon L^\epsilon,\qquad
          |D^k\operatorname{Cov}(Z,g(B,a))|
                                  \le C_\epsilon L^{-1+\epsilon}.
$$
每个固定阶的商导数只涉及有限个因子，预先缩小损失后 (5) 得证。与 (3) 合用，可将 $\theta$ 也预先选得比 (1) 的最终损失小任意固定倍。

## 绕数与副本

在零场由格轴和内部对称性，
$$
          \mu_0 Z=\binom N2\,\frac{\mathbb E W^2}L .
$$
确实只在所选格轴上给每条正边加同一角 $t$，则角流表带来的总相位为 $t L W$。对对数配分作负二阶导数再除以 $V$ 即得单平面单格轴的曲率，零场所有平面及格轴等值。于是 (3)、(5) 给 (1)。

另一方面，实配对中每圈权 $N$ 在同一角度下换成 $N-2+2\cos(t L w(\gamma))$。因此
$$
                     \mathbb E W^2=\frac2N
                         \mathbb E_{\rm 配对}\sum_\gamma w(\gamma)^2 .
$$
对普通键共同乘 $e^s$ 就是给 $K$ 加矩母函数参数 $s$。所以对上式取对数及 $\mathcal D^k$，有限图上精确等于两份累积量的差。最后由 $\rho$ 一致离零和 (1) 即得 (2)。
