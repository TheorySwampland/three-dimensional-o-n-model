# 跳跃以后不会再贴近跳跃的起点

**条件定理，研究推导待复核。** 用[全空间重配开迹](openjump.md)的条件，尤其是无接触四点 Wick 及任意指数 $p>0$ 的普通历史。取右连续代表，实际跳时集合记作 $\mathcal T$。几乎处处，同时对所有 $t\in\mathcal T$ 有
$$
 \boxed{\quad
      \inf_{t\le s\le m}|X_s-X_{t-}|>0,\qquad
      \inf_{0\le s<t}|X_s-X_t|>0 .
       \quad}                                                        \tag{1}
$$
这里说的是定标时间下的极限轨迹，包括跳时后的整个剩余时间段。没有控制原格在一次跳跃中所经过的点。

## 截至另一枚时刻的末离

写 $C=c/2$，$\mathcal L$ 为 Fourier 乘子 $1/\widehat C$，$R_w=(\mathcal L+w)^{-1}$。取有界开盒 $U$，非负光滑 $\chi$ 紧支于 $U$。另取有界开盒 $D$，与 $\overline U$ 有正距离。对每个 $\lambda>0$，
$$
           \int\chi(x)\lambda R_{1+\lambda\mathbf1_U}(x,y)
                               \mathbf1_D(y)\,dx\,dy\le C_{\chi,D}.  \tag{2}
$$
确实写 $r_\lambda=R_{1+\lambda\mathbf1_U}\mathbf1_D$。左边为
$\langle\chi,\mathbf1_D\rangle-\langle (\mathcal L+1)\chi,r_\lambda\rangle$。
由[谱上界](openspace.md#全空间时间)，$(\mathcal L+1)\chi$ 二阶可积，而 $\|r_\lambda\|_2\le\|\mathbf1_D\|_2$。

给定时刻 $s$，以 $L_s^+$ 表此后时间的占据。对所有足够小的 $\rho>0$，
$$
 \begin{aligned}
    &\int e^{-m}\sum_{t\in\mathcal T}\chi(X_{t-})
         \int_t^m \mathbf1_D(X_s)
           \mathbf1_{\{\int_t^s\mathbf1_U(X_q)\,dq=0\}}\,
                     L_s^+(B(X_{t-},\rho))\,ds\,d\mu
          \le C_{f,g,\chi,D}\rho^3 .                                 \tag{3}
 \end{aligned}
$$
在[指定一侧的外段 (1)](openremote.md)中令外段势为一，内段势为 $1+\lambda\mathbf1_U$。把 $x$ 槽乘 $\lambda\chi(x)$，$y$ 槽限在 $D$，额外 $z$ 槽限在 $B(x,\rho)$。因 $y,z$ 保持固定间隙，$B_1(y,z)\le c(y,z)$ 有界，两个端窗的响应也有界。对 $z$ 付体积后，右侧由 (2) 至多为 $C\rho^3$。

左侧非负，只保留 $x$ 在 $y$ 以前的次序，$y$ 的时刻记作 $s$，此时 $A_y=L_s^+$。对 $x$ 的时刻 $v$，权为
$$
       \lambda\chi(X_v)\,
               \exp\left[-\lambda\int_v^s\mathbf1_U(X_q)\,dq\right]dv ,
                        \qquad 0<v<s .
$$
若 (3) 中的一个 $t$ 对此 $s$ 有正贡献，则 $X_{t-}\in U$，故紧接 $t$ 以前有一整段时间在 $U$，紧接其后至 $s$ 不占 $U$ 时间。这样的 $t$ 至多一个。在该左邻段取 $\lambda\to\infty$，权集中于 $t$ 的左侧，极限质量 $\chi(X_{t-})$。开球质量关于球心下半连续，故 Fatou 给出 (3)。这里以另一时刻 $s$ 为截止，未假设离开 $U$ 以后永不返回。

## 由体积排除一次回返

固定 $0<\epsilon<1$。把 (3) 除以 $\rho^{2+\epsilon}$ 后在充分小的二进 $\rho$ 上求和，所得上界有限。因此对几乎每条路径、每个 $\chi(X_{t-})>0$ 的跳时以及几乎每个满足 (3) 两个指标的 $s$，
$$
           L_s^+(B(X_{t-},\rho))=o(\rho^{2+\epsilon})
                         \qquad(\rho\downarrow0\text{ 二进}).
$$
由[所有支撑点的下尾](openrange.md#用在支撑上)，沿几乎每个 $s$，后段占据的每个支撑点都有无穷多档违反这个关系。所以 $X_{t-}$ 不在 $L_s^+$ 的支撑中。这里必须有一个同时覆盖所有支撑点的结论，因为 $X_{t-}$ 由同一条路径选出。

最后取可数个盒及 $\chi$，使每一对不同位置均可落在 $\{\chi>0\},D$。给定一个跳时 $t$，将 $X_{t-},X_t$ 如此放置。由右连续，紧接 $t$ 以后有一整段停在 $D$，可在其中选择上述 $s$。这一段离 $X_{t-}$ 有固定距离，其后的整个范围都落在 $L_s^+$ 的闭支撑中，包括以左极限定义的终点。于是得到 (1) 第一式。原格按整条开迹反向并交换端窗，时间测度也反向；在极限中这给交换左右极限的时间反演。应用第一式即得第二式。
