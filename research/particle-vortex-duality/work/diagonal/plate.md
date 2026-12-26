# 单极点向量的物理时间谱

**研究推导，待复核。** 采用[全距离控制](lock.md#全表与轴距)的单侧族及同一归一化。这里的谱是固定空间点的正时间转移谱，已包含全部横动量。另一个按横动量零读出的 Goldstone 留数见[共同远距极限](goldstone.md)。

## 零能原子

以 $E$ 表物理能量，单格转移值为 $e^{-\epsilon E}$。对正整数 $n$，
$$
     S_\epsilon(ne_i)=M_\epsilon+
              \int_{(0,\infty)} e^{-\epsilon n E}\,\nu_\epsilon(dE).
                                                                    \tag{1}
$$
$\nu_\epsilon$ 是去掉零能原子后的正谱，转移核的零空间相当于无穷能量，在正时间不计。对每个 $\epsilon$，(1) 来自[角转移的正性及不变投影](../lattice/stiffness.md#角表示和谱锥的接入)。取 (1) 右侧给任意正物理时间 $\tau$ 的插值 $s_\epsilon(\tau)$，另记 $u_\epsilon=s_\epsilon-M_\epsilon$。则
$$
 \boxed{\quad
    c_1 E\le\nu_\epsilon((0,E])\le C_1 E,
                   \qquad 0<E\le E_0 ,
     \quad}                                                         \tag{2}
$$
$c_1,C_1,E_0$ 一次选取，与各充分细层及所选质量无关。

确实，[分离估计 (3)](lock.md#从分离值控制更远处)和相邻整数间的单调性给
$$
              c'/\tau\le u_\epsilon(\tau)\le C'/\tau
                              \qquad(\tau\ge 2).
$$
取 $\tau=1/E$ 立即给 (2) 的上界。下界取 $\tau=A/E$，则
$$
   \int_{(E,\infty)} e^{-\tau v}\,\nu_\epsilon(dv)
         \le e^{-A/2} u_\epsilon(\tau/2)\le 2 C'e^{-A/2}/\tau.
$$
固定大常数 $A$ 使此项至多 $c'/(2\tau)$ 即可。相同证明也给[横向实标号](lock.md#从分离值控制更远处) $\mathcal T_\epsilon$ 的 (2)。只需它的轴向自配对下界。用[六片](exterior.md#六片的取法)中的 $h$，$n\ge1$，镜面距原点 $n/2$。由[混合反射正性](../lattice/residue.md#混合谱矩阵)及 Ward 式，
$$
      \frac{b^2 M_\epsilon}{36}
         = |E\,\mathcal T_\epsilon(0)(Y,h)|^2
         \le E\,\mathcal T_\epsilon(0)\mathcal T_\epsilon(ne_1)
                       \,c\|h\|_2^2 .
                                                                    \tag{3}
$$
$Y$ 是 Poisson 边量，它的反射范数由普通二阶矩放大后用 $cI$。保留角侧的反射距离即得 $c''/(\epsilon(n+1))$ 下界。

沿[分离二点收敛的子列](lock.md#物理尺度的锁定)，对每个 $\tau_0>0$ 有有限测度弱收敛
$$
  e^{-\tau_0 E}\big(M_\epsilon\delta_0+\nu_\epsilon\big)
         \ \longrightarrow\
  e^{-\tau_0 E}\big(M\delta_0+\nu\big).
                                                                    \tag{4}
$$
这里 $\nu$ 在 $(0,\infty)$ 上，保留 (2) 的同阶界。确实 $s_\epsilon(\tau_0/2)$ 有界，给高能紧性。每个正时间插值因单调夹逼收敛到 $S(\tau e_i)$。Laplace 变换唯一性确定所有 $\tau_0$ 的共同极限，(2) 使正能量部分不能在零点堆积。于是
$$
 \lim_{\epsilon\to0}\,(M_\epsilon\delta_0+\nu_\epsilon)(\{0\})
                  =(M\delta_0+\nu)(\{0\})=M .
$$
这也是先取远距平台、再去格距与先去格距、再取远距的交换。即使原序列有多个极限，也不会在任一收敛子列中出现额外零能原子。

## 高能增长

点向量在正时间留隙后有有限谱质量，但缩短间隙有指数代价。设 $a_b=b^2/(4\pi c_e^2)$，则
$$
       \boxed{\qquad
             \log\nu((0,E])=2\sqrt{a_b E}+O(E^{1/4}+\log E)
                              \quad(E\to\infty).
          \qquad}                                                   \tag{5}
$$
只用[全距离控制 (5)](lock.md#物理尺度的锁定)。设
$u(\tau)=\int e^{-\tau E}\nu(dE)$，则
$$
             u(\tau)\asymp \tau^{-2\Delta_b}\exp(a_b/\tau)
                                                    \quad(0<\tau<\tau_*).
$$
由 $\nu((0,E])\le e^{\tau E}u(\tau)$ 取 $\tau=\sqrt{a_b/E}$ 得上界。

给下界时，在归一的 $e^{-\tau v}\nu(dv)$ 下考察
$W=\tau^{3/2}(v-a_b/\tau^2)$。对 $t=\pm1$，
$$
            E_\tau e^{tW}
                  =e^{-t a_b/\sqrt\tau}
                        \frac{u(\tau-t\tau^{3/2})}{u(\tau)}\le C.
$$
展开倒数时 $t a_b/\sqrt\tau$ 抵消，剩余阶有界。故某固定 $K$ 下，$|W|\le K$ 的概率至少 $1/2$。对大 $E$ 取小 $\tau$ 满足 $E=a_b/\tau^2+K\tau^{-3/2}$。在上述区间中去掉 $e^{-\tau v}$，得
$$
        \nu((0,E])\ge\tfrac12 u(\tau)
                                   e^{a_b/\tau-K/\sqrt\tau}.
$$
由于 $2\sqrt{a_b E}=2a_b/\tau+O(\tau^{-1/2})$，即得 (5)。

还可把首项带回共同变化的格距。若 $E_\epsilon\to\infty$ 且 $\epsilon\sqrt{E_\epsilon}\to0$，则
$$
             \log\nu_\epsilon((0,E_\epsilon])
                         \sim 2\sqrt{a_b E_\epsilon}.               \tag{6}
$$
事实上 $\tau\to0,\ \tau/\epsilon\to\infty$ 时，按[实格距式 (2)](lock.md#全表与轴距)和轴上的格 Green 渐近，在相邻两格间都有 $\tau\log u_\epsilon(\tau)\to a_b$。取 $\tau=\sqrt{a_b/E_\epsilon}$ 得上界。固定 $0<\delta<1$，下界取 $E_\epsilon=(1+\delta)a_b/\tau^2$。用 $u_\epsilon((1\pm\eta)\tau)/u_\epsilon(\tau)$ 及指数 Markov，先对 $\delta$ 取足够小的 $\eta>0$，则在归一倾斜下 $v$ 离开 $[(1-\delta)a_b/\tau^2,(1+\delta)a_b/\tau^2]$ 的概率至多 $2e^{-c_\delta/\tau}$。例如右端的对数乘 $\tau$ 后上极限为 $a_b(\eta/(1-\eta)-\eta(1+\delta))<0$，左端同理。去掉倾斜再送 $\delta\downarrow0$，得到 (6)。未对 $E$ 达到 $\epsilon^{-2}$ 的情形作此断言。
