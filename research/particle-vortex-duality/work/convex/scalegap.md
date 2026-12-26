# 实恒源压力的严格整数放大

**研究定理，推导待复核。** 沿用[非零磁密度的热增量](strictflux.md)。$n$ 为单位向量，$g_t(h)=G(t,hn)$，$r_\pm=P'_\pm(t)$，$\sigma(t)=c_e^2w_{t+}$。取 $h>0$，记
$$
       b_+=\partial_{h,+}g_t(h),\qquad
       D_t(v)=P(t+v)-P(t)-vr_+ .
$$
热源方向由质量增量而非裸格步参数计量。

## 结论

任意整数 $k\ge2$ 都有
$$
    \boxed{\quad
        g_t(kh)-k^2g_t(h)
           \ge (k^2-1)\sup_{v\ge0}
                         \{c v b_+^{p_0}-D_t(v)\}.
       \quad}                                                       \tag{1}
$$
$c,p_0$ 可在给定 $t,h$ 紧集上固定，不必依赖 $k$。故在 $g_t(h)>0$ 处有严格整数放大。即使 $g_t(h)=0$，只要 $b_+>0$，右端仍严格正。特别
$$
       G(t,H)>\tfrac12\sigma(t)|H|^2
                           \quad\text{只要 }G(t,H)>0.              \tag{2}
$$
这在全质量轴逐点成立，包括任意热折点。右端为零时 (2) 是同义式，内容是有正 Maxwell 留数时没有任一非零磁源取到二次下界。

## 保留模长边缘的熵

在有限环面，取 $X$ 为真实恒源 $hn$ 的磁指数。给定全部标量模长 $\rho$，写 $M_j=E_0[e^{jX}\mid\rho]$，令 $\pi_0,\pi$ 分别是无磁源及剂量一的模长边缘。由[条件角积分的整数放大](parabola.md#联合放大的不等式)，$M_k\ge M_1^{k^2}$。故
$$
 \begin{aligned}
      \log E_0 e^{kX}-k^2\log E_0 e^X
        &\ge\log E_{\pi_0}(d\pi/d\pi_0)^{k^2}\\
        &\ge(k^2-1)\operatorname{Ent}(\pi\mid\pi_0).
 \end{aligned}
$$
第二行直接在 $\pi$ 中用 Jensen。热读数 $-T_N(1)/(2e)$ 是 $\rho$ 的函数，故
$$
     \frac1V\operatorname{Ent}(\pi\mid\pi_0)
           \ge v r_1 -[P_{N,V}(t+v)-P_{N,V}(t)]
                                      \qquad(v\in\mathbb R).
$$
$r_1$ 是当前磁源的热斜率，$P_{N,V}$ 用同一热中心。若 $(t,hn)$ 为联合压力可微点，则在两重极限 $r_1\to \partial_t p(t,hn)$。这个热斜率至少是 $P'_-(t)+c(\partial_h g_t(h))^{p_0}$，由[严格下界 (1)](strictflux.md#结论)即得。

在一般点取质量严格更大的联合可微点 $(t_j,H_j)$ 趋近，选
$$
            t_j-t=o(\epsilon_j),\qquad
               H_j=hn+\epsilon_j n+o(\epsilon_j)
                           \qquad(\epsilon_j\downarrow0).
$$
此时磁斜率趋于 $b_+ n$，因为次梯度单调性和闭图使每个聚点在方向 $n$ 上取到最大投影，且磁斜率沿源方向。又 $P'_-(t_j)\to P'_+(t)$。将上节在这些点的压力界取极限，再对 $v\ge0$ 优化即得 (1)。正性用 $D_t(v)=o(v)$ 以及 $b_+\ge g_t(h)/h$。若 $\sigma(t)>0$，则 $g_t(h/2)>0$，所以
$$
         g_t(h)>4g_t(h/2)\ge \tfrac12\sigma(t)h^2 .
$$
末项用[精确二次项的全局下界](../guard/equality.md#结论)，证明 (2)。

## 严格超过二次项的幅度

对 $\sigma(t)>0$，由于[磁强凸性](../guard/physical.md#平行四边形)，$b_+\ge\sigma(t)h$。若另有 $D_t(v)\lesssim v^q$ 于小正 $v$，$q>1$，则在充分小 $h>0$，
$$
       g_t(h)-\tfrac12\sigma(t)h^2
                     \gtrsim h^{p_0q/(q-1)} .
$$
这是 (1) 在 $h/2$ 的 $v$ 优化。该幂不如[留数变化的四阶下界](quartic.md)在正则点的幂，优点是不必求留数导数。还可用 (1) 的 $k=2$ 沿 $h/2^j$ 求和，
$$
   g_t(h)-\tfrac12\sigma(t)h^2
       \ge 3\sum_{j\ge1}4^{j-1}
          \sup_{v\ge0}\left\{c v
                   [\partial_{h,+}g_t(h/2^j)]^{p_0}-D_t(v)\right\}.
$$
该式只用右活动热代价，在留数为零处也成立。等价的严格密度界为
$$
            A(t,kB)<k^2 A(t,B)\qquad(B\ne0,\ k\ge2\text{ 为整数}) .
$$
事实上对 $kB$ 取任一支撑磁源 $kH$。若 $G(t,H)>0$，用严格放大再取 $B$ 的 Fenchel 不等式即可。若 $G(t,H)=0$ 但 $G(t,kH)>0$，同样严格。两者都为零时 $h_*(t)>0$，而 $|H|\le h_*(t)/k$，故 $H\cdot B<A(t,B)$ 直接给出严格性。相应地在 $\sigma(t)>0$ 时
$$
                  A(t,B)<\frac{|B|^2}{2\sigma(t)}
                                        \qquad(B\ne0).
$$
因为磁共轭的最大点非零，而该点有 (2)。没有把整数放大推广至任意实倍率。
