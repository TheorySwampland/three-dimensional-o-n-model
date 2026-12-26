# 化学势基态及真空方片的置换代价

**条件定理，研究推导待复核。** 取[置入估计](import.md)的临界 XY 条件和同一局部网 $\mathcal N$，内部旋转 $\gamma_\theta$ 使 $Z$ 乘 $e^{i\theta}$。以下先在这一份相对论性场内比较两种状态，不假设存在应力张量的局部能量密度。

## 一份非真空的表示

取实化学势 $\mu$，记
$$
       \beta_s=\alpha_s\gamma_{-\mu s},
       \qquad p_{\rm X}(\mu)=c_*|\mu|^3 ,
$$
其中 $\alpha$ 是物理实时间平移。设 $\sigma$ 为局部正规、空间平移不变的 $\beta$ 基态，即在其循环表示 $\pi$ 中有
$$
    e^{isK}\pi(A)e^{-isK}=\pi(\beta_s A),\qquad
                  K\ge0,\qquad K\xi=0
$$
且 $\xi$ 表循环单位向量。先设一枚[单位时空窗](import.md#电荷及平均)的 $\sigma(|J|)<\infty$，写 $b=\sigma(J)$。磁通密度的符号由局部荷对 $Z$ 的作用来确定。

令 $S=(-1/2,1/2)^2$，取 $W\to\infty$，$0<\eta<1/10$。在真空空间和这份表示上用
$$
           D=(H-\mu Q)\otimes1+1\otimes K .
$$

考虑[置入估计](import.md#允许只知道总能量差)的局部收缩列 $B$，第一份支在 $(1+\eta)WS$、时间宽 $o(W)$ 内，第二份不作支撑要求。写
$$
       \psi=B(\Omega\otimes\xi),\quad p_W=\|\psi\|^2,\qquad
                           \langle D_+\rangle_\psi<\infty .
$$
在方片 $W S$ 内，要求如下两条边缘支配。时间区间取 $(-s_0,s_0)$，其中 $s_0=s_0(W)\to\infty$ 可任意慢。也可在每项固定精度下只取足够大的固定 $s_0$。
$$
 \begin{aligned}
    \langle A\otimes1\rangle_\psi &\le\sigma(A),\\
    \langle 1\otimes\pi(A)\rangle_\psi &\le\omega(A)
             \qquad (0\le A\in\mathcal N((-s_0,s_0)\times W S)).
 \end{aligned}                                                       \tag{1}
$$
$\omega$ 为真空。全交换后再用同内区交换的收缩筛选可给这种支配。取 $p_W\to p>0$，并在以下任选一项。

* $p=1$。
* 对每个 $M>0$，有界截断 $J^{(M)}=\max(-M,\min(M,J))$ 在 $\sigma$ 的空间平移平均于均方趋于常数 $\sigma(J^{(M)})$。这里可用递增的实数 $M$ 序列。例如空间平移在 $\sigma$ 的循环表示里只有常数不变向量即够。

## 置换代价

记 $a_*=2/(3\sqrt{3c_*})$。则
$$
 \boxed{\quad
   \liminf_{W\to\infty}\frac{\langle D\rangle_\psi}{p_W W^2}
      \ \ge\
    a_* |b|^{3/2}-\mu b + c_*|\mu|^3
                   -\big((1+2\eta)^2-1\big)c_*|\mu|^3 .
 \quad}                                                             \tag{2}
$$
最后一项只付给第一份操作的外侧缓冲。若任意小 $\eta>0$ 都可沿某列使左边非正，则严格凸性给
$$
                   b=p_{\rm X}'(\mu)=3c_* \mu|\mu|.                 \tag{3}
$$
可允许每个 $\eta$ 都有不同的 $p>0$。此结论没有预设非真空态拥有能量密度。

### 第一份的局部荷

任取实光滑 $g$ 紧支于 $S$，由 (1) 得
$$
             W^{-2}\langle J_W(g)\otimes1\rangle_\psi
                           \longrightarrow p b\int g .             \tag{4}
$$
先将 $J$ 换成有界截断。$p=1$ 时两个正泛函的差范数为 $1-p_W$，即得。另一个情形在 $\sigma$ 下取平均的中心二次矩，再由 (1) 及 Cauchy 处理。均方收敛对任意光滑权可由矩形分割与空间平移不变性得到。撤去截断时两边除面积的误差和至多为 $2\|g\|_1\sigma(|J-J^{(M)}|)$。这里使用了[置入估计 (2)](import.md#允许只知道总能量差)的可积性，故向量上的时空流积分和一阶矩相同。

### 第二份的剩余能量

有
$$
            \liminf_{W\to\infty}
               W^{-2}\langle K\rangle_\psi\ge p c_*|\mu|^3 .       \tag{5}
$$
$\mu=0$ 时直接成立。否则，任给 $\delta>0$，可以固定空间胞边长 $d$ 和一份有限局部通道 $V_i$，位于胞内固定有限时带，同相邻胞有严格类空余量，其能量 $E$ 和平均荷 $q$ 满足
$$
        \sum_i V_i^* V_i=1,\qquad
        \frac{E-\mu q}{d^2}\le -c_*|\mu|^3+\delta .
$$
确实，在[最优通道 (2)](../shell/channel.md#结论)中取大平均荷，在单位胞内稍缩支撑并取足够薄的时带，使 $E/|q|^{3/2}$ 从上任意接近 $a_*$。用[同模型的有限光滑列](instrument.md#磨光时间和截断标签)近似，每项荷确定且对时间作用按范数光滑。取 $q$ 与 $\mu$ 同号，把胞及支撑伸缩到 $q/d^2=3c_*\mu|\mu|$，伸缩前的能量除以 $d$ 即可。这里 $d$ 和所需时间宽度允许依赖 $\mu,\delta$，先于 $W$ 固定。

引入有界局部自伴算子
$$
               C=\sum_i V_i^*[H-\mu Q,V_i],
                       \qquad \omega(C)=E-\mu q .
$$
局部性来自支撑在短时移动后略加宽，及代数对范数极限封闭。因 $\pi$ 实现 $\beta$，在第二份空间有
$\pi([H-\mu Q,V_i])=[K,\pi(V_i)]$。在 $W S$ 里排所有完整胞，记中心集为 $\Lambda$。用乘积通道作用于第二份，在每列上用 $K\ge0$ 并求和即得
$$
        0\le\langle K\rangle_\psi+
            \big\langle 1\otimes
                      \pi\big(\sum_{x\in\Lambda}\tau_x C\big)
                                                    \big\rangle_\psi .
$$
这一步对 $\operatorname{Dom}K$ 由乘积法则、不同胞短时类空及保幺性逐项得到，再由有界的时间导数延至型域。可对格网偏移在单胞内平均，和式换为 $d^{-2}$ 乘所有允许中心上的空间积分。因真空空间聚簇，减去 $\omega(C)$ 后的面积平均在真空向量上范数趋零。由 (1) 同样的平均作用于 $\psi$ 也趋零，故
$$
       \liminf W^{-2}\langle K\rangle_\psi
                    \ge -p\,\omega(C)/d^2
                    \ge p(c_*|\mu|^3-\delta).
$$
撤去 $\delta$ 得 (5)。

### 两侧合并

在[置入不等式 (2)](import.md#允许只知道总能量差)中代入 (4) 和 (5)，得
$$
   \liminf_{W\to\infty}\frac{\langle D\rangle_\psi}{p_W W^2}
      \ge c_*|\mu|^3 + b\int g - c_*\int|\mu\chi+g|^3 .
$$
从上逼近 $\chi=\mathbf1_{(1+2\eta)S}$，从内部逼近 $g=(v-\mu)\mathbf1_S$。只在送完 $W$ 后才逼近，故各项可用通常的支配收敛。对 $v$ 取上确界，得到 (2)。式 (5) 使用第二份的基态条件，式 (4) 只用其空间不变性和局部密度。
