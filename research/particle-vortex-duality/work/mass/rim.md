# 守恒流质量测度在二倍阈值处的幂次上界

**条件定理，研究推导待复核。** 取[正可见磁质量](bisect.md)的升温列，$M=M_\Phi>0$。用[纯磁热流](../radial/ward.md) $W$，单位荷归一为一。若用[临界磁投影取等](../radial/purity.md)，则可直接取实际流，$M=\mu$。质量测度用[横向表示](../radial/purity.md#为什么允许用-lorentz-谱分解)的 $d\rho(m)$，即真空 Gram 为
$$
       (p^i p^j-m^2g^{ij})\,d\rho(m)
                 \frac{d^2\mathbf p}{(2\pi)^2\,2E},
          \qquad p=(E,\mathbf p),\quad E=\sqrt{m^2+|\mathbf p|^2}.
$$
取
$$
         1<\theta<2(3-d_0)-1,\qquad
                         \sigma=\frac{\theta}{\theta+4-4\Delta}
                                      >\frac13 .
$$
则 $r=2M$ 是谱支撑下端，且
$$
     \boxed{\quad
              0<\rho([r,r+d])\le C d^\sigma\qquad(0<d\le1).
          \quad}                                                    \tag{1}
$$
常数可在剂量有界、$M$ 落在正紧段时共用。因而对分离距离 $L\ge1$ 的时间轴两点有
$$
      C_\perp(L)\le C L^{-1-\sigma} e^{-rL},\qquad
      C_\parallel(L)\le C L^{-2-\sigma} e^{-rL} .                    \tag{2}
$$
法向取带反射负号的值。这给[不含阈值原子](onset.md)的定量补充。实际流另有[每一窄窗的正下界](../thermal/weight.md)。没有由两界确定真实阈值指数。

## 先对固定宽度的包读横谱

用[有限腿磁包](../radial/purity.md#固定磁腿数的任意精度制备) $J_h$ 及一枚切向分量 $i$。令 $d\sigma_h,d\lambda_h$ 为该包的横、纵质量测度。固定宽度的欧氏包在大于 $h$ 的正高度制备，正谱公式来自互离两包的向量协变，不要求固定宽度包就是实时间点场。其磁空间向量在中性去真空部，故只在 $m\ge r$ 有谱。

在时间距离 $L\ge2$ 处，用[逐色 Wick 的两条跨边](rapid.md#反射范数中的两条跨组线)，但保留长度 $L-2h$ 而非减半。由 $G(L-2h)\le C L^{-1} e^{-ML}$，
$$
              \|[J_{h,i}(L/2,0)]\|^2
                          \le C h^{4\Delta-4} L^{-2} e^{-rL}.
$$
另一方面，取 $m\in[r,r+1/L]$、$|\mathbf p|\le L^{-1/2}$，则 $E\le r+C/L$、$p_i^2+m^2\ge r^2$，纵谱给非负贡献。因此
$$
        \|[J_{h,i}(L/2,0)]\|^2
                     \ge c L^{-1}e^{-rL}\,\sigma_h([r,r+1/L]).
$$
后面只用切向分量。法向分量的横谱系数在零空间动量处为零，不能直接作同样的反向估计。二式给
$$
                  \sigma_h([r,r+d])\le C h^{4\Delta-4}d
                                        \qquad (0<d\le1/2).         \tag{3}
$$

## 只在低质量段替换

由[低质量段上的包差](../radial/longitudinal.md#纵谱的高质量尾)以及[二进宽度求和](rapid.md#反射范数中的两条跨组线)，$W-J_h$ 在固定有界质量段的横、纵总重至多 $C h^\theta$。三份向量的横谱在任一指定区间 $I$ 上满足
$$
             \sqrt{\rho(I)}
                          \le\sqrt{\sigma_h(I)}+
                                      \sqrt{\sigma_{W-J_h}(I)} .
$$
例如在固定正高度，令空间分量沿垂直于 $\mathbf p$ 的单位方向，限制 $1\le|\mathbf p|\le2$ 及 $m\in I\subset[r,r+1]$。此时纵谱消失，横谱系数为 $m^2$。乘相同的有界谱函数撤去正传播、轨道因子及这一系数，再取该动量环的归一面积，所给三份总重就是同一 Hilbert 范数的平方。由 (3) 取 $h=d^{1/(\theta+4-4\Delta)}$，得 (1) 的上界。较大 $d$ 用[有限段质量上盖](../radial/lift.md#缩放到原点时的误差)。严格正由[单位荷的实际阈值](../radial/ward.md#结论)给出。

最后在整条质量轴上对动量积分。对每一个空间分量及法向分别有
$$
 \begin{aligned}
        C_\perp(L)&=\frac1{4\pi L}\int e^{-mL}
                           (m^2+m/L+L^{-2})\,d\rho(m),\\
        C_\parallel(L)&=\frac1{4\pi L}\int e^{-mL}
                            (2m/L+2L^{-2})\,d\rho(m).
 \end{aligned}
$$
用 $|\mathbf p|\,d|\mathbf p|=E\,dE$ 和角平均即可。近端按 $1/L$ 分段应用 (1)，远端保留固定单位的指数矩，得 (2)。同理，对每个 $0<\alpha<\sigma$ 有 $\int_{[r,r+1]}(m-r)^{-\alpha}d\rho(m)<\infty$。若磁通流与这里的流相配，在相同的物理长度与通量归一化下也必须满足这些结论。
