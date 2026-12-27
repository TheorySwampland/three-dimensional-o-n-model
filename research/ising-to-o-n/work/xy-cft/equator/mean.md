# 在有限个强度上只读实际磁压强

**研究推导，待复核。** 沿用[北极与全球均值](center.md)的时间平均 $[\,\cdot\,]$，$L=\varepsilon^{-1/3}$。$\varepsilon$ 只需要控制平均窗及规定余量内的实际速度包络。在[全部聚点不动](global.md)后使用整轴，故 $h(u)=-(\log\mathfrak a)'(u)\in[.49,.76]$ 于所有充分晚的 $u$。

## 结论

令 $D_s(x)=1+s|x|^2/4$，$\zeta$ 为在 $[0,1]^3$ 上均匀的格相位。只用第一色磁场及其二点标尺，定义
$$
 \begin{split}
   W_*(t,s)=\int_{[0,1]^3}\log E\exp\Big[
        \sum_{z\in\mathbb Z^3}
         \frac{e^{-3t}D_s(x_z)^{-3}\cos\theta_z}
                  {\mathfrak a(t+\log D_s(x_z))}
                                  \Big]\,d\zeta,\qquad
                           x_z=e^{-t}(z+\zeta).
 \end{split}                                                       \tag{1}
$$
$\mathfrak a$ 为[实测二点的平滑单位](contact.md#尺度和磁单位)。取任意充分小的固定 $\beta>0$，$s_0=\varepsilon^\beta$。有固定整数 $N$ 和 $\alpha>0$，使只要 $c_0,\ldots,c_{N+1}$ 满足
$$
        \sum_{j=0}^{N+1}c_j=1,\qquad
        \sum_{j=0}^{N+1} c_j 2^{j(k-3/2)}=0
                                \quad(0\le k\le N),
                                                                    \tag{2}
$$
就有
$$
 \boxed{\qquad
         G_{t_*}=-\sum_{j=0}^{N+1} c_j[W_*(t,2^j s_0)]
                               +O(\varepsilon^{1+\alpha}).
       \qquad}                                                     \tag{3}
$$
$G$ 为[原格校正](step.md)。$\alpha$ 及 $N$ 可依赖 $\beta$；$N$ 及 $L$ 都在使用具体场以前固定，其中 $L$ 只通过 $\varepsilon$ 取值。系数直接用
$$
          \sum_j c_j X^j
              =\prod_{k=0}^N
                 \frac{X-2^{k-3/2}}{1-2^{k-3/2}}
$$
取定。(1) 中没有原格应力、物理三次点或对数格长导数。

## 在曲率两端截短

把[实际校正](step.md#两端抹去的积分)里的 $H+P+B_R$ 记为 $Z$。在 $s\le1$ 可把[两端估计 (1)](curvature.md#结论)的前三行延长到任意预定的 $N$ 阶，即
$$
       Z=\sum_{k=0}^N z_k(t)s^k+O_N(s^{N+3/4})+\mathcal R,\qquad
       P=\varepsilon\sum_{k=0}^N p_k(t)s^k
                             +O_N(\varepsilon s^{N+3/4})+\mathcal R .
                                                                    \tag{4}
$$
系数有界。说明余项。按该页在半径 $B=C_N\log(e/s)$ 先截源，在 $0\le u\le s$ 上对曲率变量 $u$ 求 $N+1$ 阶导数。每次产生的场及 $\log l$ 方向都只付 $B$ 的固定次幂，标量测量用[缩孔的参数版](transfer.md#有限次参数微分)。$B_R$ 在求导以前先按该页的 $z=-e^{t+\theta\lambda_s(x)}x$ 换元，所有阶数仍保留 $|x|^2$ 于零点，因 $\lambda_s(0)$ 恒为零且为光滑径向。近端核用 $|x|^{-3-6\nu}$ 型上盖。各阶在 $B,2B$ 两只截断间的差仍有指数，因为所用阶数固定，沿稍大的实段先作高阶差分插值即可，所需宽度只为 $B^{-2}$ 的固定倍。定义系数时上取 $C_N'M$ 的共同截断。先选定 $N$，再令 $C_N$ 充分大，$s^{N+1} B^{C(N)}\le C'_N s^{N+3/4}$。这给 (4)。$N$ 的加大不改变[换极式 (1)](center.md#结论)中已取定的固定幂次，该处只需少数参数导数。

设 $S=\varepsilon^{-2}$。对时间图内的函数 $Q$ 置
$$
        \pi Q=\frac V2 \sum_j c_j
                 \int_{2^j s_0}^{S} Q(s)\,s^{-5/2}\,ds .
$$
则
$$
        G_t=-\pi Z+O_N(s_0^{N-3/4}+S^{-1})+\mathcal R.              \tag{5}
$$
事实上小端每个幂的有限部都由 (2) 准确实现，见[两端抹去的积分](step.md#两端抹去的积分)，余项直接积分。大端由[两端估计 (2)](curvature.md#结论)。同样 $\pi P=O(\varepsilon)$，且
$$
         |\pi(2s\partial_s-3)P|
             \le C_N\varepsilon(s_0^{N-3/4}+S^{-1})+\mathcal R ,    \tag{6}
$$
因为只余两端 $V s^{-3/2} P$ 的差。这里所有用到的指数小量在真正的格长端点扣除时按[原格校正](step.md)的顺序取，支付该处的小曲率负幂以后仍为 $\mathcal R$。

## 留住一次时间平均

由[换极 (1)–(2)](center.md#结论)，在 $s_0\le s\le\varepsilon^{-\beta}$ 有
$$
      [\overline H+\overline P]
            =[Z]-\bar\lambda[(\partial_t+2s\partial_s-3)P]
                      +O(\varepsilon^{1+\delta}(1+s+s^{-1})^C).
$$
选 $\beta$ 充分小，按 $\pi$ 权积分余项可付 $C\varepsilon^{1+\delta/2}$。在 $\varepsilon^{-\beta}\le s\le S$，只比较 $[\overline H+\overline P]$ 和 $[Z]$，用[大曲率上盖 (3)](center.md#结论)取 $\tau<\beta/2$，按权积分代价至多 $C\varepsilon^{1+\beta/2}$。截到 $\varepsilon^{-\beta}$ 的分部项可直接按 (6) 使用，只把 $S^{-1}$ 换成 $\varepsilon^\beta$。截到这里的 $\pi P$ 仍是 $O(\varepsilon)$，把时间导数移给 $j_L$ 只付 $C\varepsilon/L$。可在每只时间图用光滑单位分解，[重叠图的误差](latitude.md#球面单位)仍是 $\mathcal R$。这里曲率端点 $s_0,S$ 在整个平均窗内不随时间移动。

取 $\beta(N-3/4)>2$。这些估计和 (5) 给
$$
   [G_t]=-[\pi(\overline H+\overline P)]+O(\varepsilon^{1+\alpha})
                     \qquad(0<\alpha<\min(\delta/2,\beta/2,1/3)).
                                                                    \tag{7}
$$
[一步有界增量 (5)](step.md#真实的一步)使 $[G_t]$ 与 $G_{t_*}$ 相差 $O((1+L)\varepsilon^2)$。右边的系数来自[全球平均 (1)](latitude.md#球面方程)，
$$
       -\frac V2 s^{-5/2}(\overline H+\overline P)
                                  =\partial_s W(t,s)+\mathcal R .
$$
因而 (7) 正是 $[W(t,S)]-\sum c_j[W(t,2^j s_0)]$ 加所列误差。用 $r=S^{-1/2}$ 作单位，源上盖为 $C r^{2.2}(1+|x|)^{-4-\eta}$，所以 $0\le W(t,S)\le C S^{-2.2}$，直接用零场 Wick 即可。

## 只读磁场

在 $s+s^{-1}\le2\varepsilon^{-2}$ 范围，$W$ 可换成 (1) 至 $\mathcal R$。确实实际源的压强在非负方向按[局部点均值](double.md#磁点在有界场中的局部上盖)有上界，或直接从零场协方差及[有场协方差上盖](../../lee/response.md#正场与分离源)沿场强积分。尾部用 $4+\eta$ 次衰减，其范数损失只有 $\varepsilon$ 的固定负幂。将源卷积移回自旋格胞后，用源的一阶导数积分上盖，可以同样去掉卷积及格胞常值近似。$t$ 足够晚时，$\mathfrak a(t+\log D)$ 的长度指数在 $[.49,.76]$，故全尾也可直接求和，定义 (1) 有限。至此得到 (3)。

(3) 的改进在于把逐点 $O(\varepsilon)$ 的标量端点代价，换成固定数目个磁压强和 $O(\varepsilon^{1+\alpha})$。时间平均窗内每个强度都使用真实的局部磁单位。没有把这一单位冻结在 $t$ 或某个参照场。
