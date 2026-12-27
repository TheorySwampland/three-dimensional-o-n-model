# 一根隐轴上的光滑扰动只付同一非负窗的真实磁压强

**研究推导，待复核。** 从原单元[正场控制投影压强](../../../ising-to-o-n/work/uniform-phase-diagram/center/pressure.md#一方差估计中的条件磁化)出发。在同一有限图作两种符号的对称化，同时把各点权重保留到最后。原式的反号条件、齐次窗口及切盒误差都不再需要。

## 结论

任一有限零场铁磁单位球面图，$N\ge2$。取一根轴 $T$，其余 $N-1$ 根坐标记作 $z$。令 $a_i\ge0$，记
$$
             X=\sum_i a_i T_i,\qquad \Psi(h)=\log\mu e^{hX}.
$$
实光滑函数 $F(z)$ 满足
$$
 \sup_z |\nabla_i F|\le a_i,\qquad
 \left|\nabla^2 F(z)[v,v]\right|
                              \le\sum_i a_i |v_i|^2
                                \qquad\text{对所有 }z,v .
$$
可有跨全图的二阶项。则对任意实 $s$，
$$
 \boxed{\quad
    \log\mu e^{s(F-\mu F)}+\log\mu e^{-s(F-\mu F)}
        \le \tfrac{38}{15}\Psi(4s)
        \le \tfrac{304}{15}\,s^2\mu X^2 .
      \quad}                                                        \tag{1}
$$
特别两份中的任意一份都适用此上界，常数不读图或场。右侧是**真实有限图的同一位置、同一权重**的磁窗。实际余弦型或二次型的扰动可分成固定数目这样的函数，再用 Hölder 合并。

## 同时保留两个符号

写
$$
      P(h,t)=\log\mu e^{hX+t(F-\mu F)},\qquad
                   Q(h,t)=P(h,t)+P(h,-t).
$$
$P\ge0$，且关于 $h$ 偶而凸。$Q$ 关于 $t$ 同样偶而凸。在 $h\ge4s>0,\ |t|\le s$ 时，用[符号输运中的带扰动方差 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#一非局部势)，各点实际场取 $h a_i$，在 $y_i=\sqrt{h a_i}z_i$ 中 $tF$ 的 Hessian 算子范数至多 $1/4$。零权处不读，或先补一个趋零的量。给定投影的条件均值记为 $m_i$。保留该式的中间项，得
$$
    P_{tt}(h,t)
       \le 2 E_{h,t}\sum_i \frac{m_i}{h a_i}|\nabla_i F|^2
          \le \frac2h P_h(h,t)
          \le \frac2{h^2} P(2h,t).
$$
前两步跟[原压强式 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/center/pressure.md#一方差估计中的条件磁化)一样。现在对 $Q$ 从零积分二次，用 $Q_t(h,0)=0$ 及 $Q(2h,t)\le Q(2h,s)$，得到
$$
            Q(h,s)\le 2\Psi(h)+(s/h)^2 Q(2h,s).
$$
由[单窗的 Lee–Yang 乘积](mean.md#单窗的四阶参数)，$\Psi(2h)\le4\Psi(h)$。从 $h=4s$ 起倍增时，第 $j$ 步的系数是 $4^{-j}/16$。若保留首步 $1/16$ 而以 $1/64$ 上盖第 $j\ge1$ 步，则在 $\Psi$ 归一后首步系数至多 $1/4$，其后至多 $1/16$。为直接记录常数，对累积到第 $j$ 层的系数有
$$
         \frac{\Psi(2^j h)}{\Psi(h)}
                   \prod_{\ell=0}^{j-1}\frac{4^{-\ell}}{16}
                     \le 4^{-j(j+1)/2}.
$$
固定有限图上 $Q(2^j h,s)=O(1+2^j)$，故尾项趋零。于是
$$
          Q(0,s)\le Q(4s,s)\le
                 2\left(1+\frac{1/4}{1-1/16}\right)\Psi(4s).
$$
右侧常数为 $38/15$。若只要统一上盖可取三。最后用
$\Psi(h)\le h^2\mu X^2/2$ 即得相应的二次式。
