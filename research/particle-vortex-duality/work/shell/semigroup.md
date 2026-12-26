# 正交场抽取后再加横场的平方和公式

**研究推导，待复核。** 在[一次正交场抽取](orthogonal.md)中，不只控制二次矩。取同一有限图、旧纵场 $h=u+v$、非负测试 $f$，记
$$
    B_p(t)=\langle e^{tY_f}\rangle_{p,h},
               \qquad B(t)=B_1(t).
$$
以 $\mathbb E_t$ 表示按 $tf$ 作正交场抽取，得到路数 $N$、余振幅 $p$。即使 $f$ 在不同位置取值不同，下面也只要求前后用同一张表的倍数。

## 恒等式

对 $\lambda\ge0$ 及实数 $s$ 有
$$
 \boxed{\qquad
      \mathbb E_t\big[\lambda^N B_p(s)\big]
                 =\frac{B(\sqrt{\lambda t^2+s^2})}{B(t)} .
 \qquad}                                                            \tag{1}
$$
角括号内再取 $2k$ 阶即得
$$
     \frac{\mathbb E_t\langle Y_f^{2k}\rangle_{p,h}}{(2k-1)!!}
                      = \left(\frac{2}{t^2}\right)^k \mathbb E_t (N)_k
                 \qquad(t>0).
$$
其中 $(N)_k=N(N-1)\cdots(N-k+1)$。

具体地，用 $A_j$ 记 $j$ 条有序 $f\to f$ 未归一真实直配的总质量。对 $B_p(s)$ 按相同直配展开，在抽完 $n$ 条后再取 $j$ 条，得到 $A_{n+j}$。故 (1) 左边乘 $B(t)$ 后为
$$
       \sum_{n,j\ge0}\frac{(\lambda t^2)^n s^{2j}}{2^{n+j}n!j!}\,
                              A_{n+j}=B(\sqrt{\lambda t^2+s^2}).
$$
保留最后余图的有界函数也一样，只须在右侧乘上以 $\sqrt{\lambda t^2+s^2}$ 作一次抽取后的相应均值，左侧则在 $B_p(s)$ 内按 $s$ 抽取后再读该函数。第二次之前有 $B_p(s)$ 改权。直接把两个已经归一的核相乘一般没有平方和公式。

## 全阶控制同一份余图

若原图撤场时 $\|Y_f\|_{2k,0}\le C_0 k^\theta$，$0<\theta<1/2$，取
$$
             \delta=1-2\theta,\qquad b=\delta/(1-\theta).
$$
则对 $t\ge1$，任意实 $s$，
$$
       \mathbb E_t B_p(s)\le \exp(C s^2 t^{-b}).
$$
事实上令 $P=\log B$，有 $rP'(r)\le P(2r)\lesssim r^{1/(1-\theta)}$ 于 $r\ge1$，见[条数估计](orthogonal.md#单窗的临界结果)。故 $dP(\sqrt v)/dv\lesssim v^{-b/2}$，由 (1) 在 $[t^2,t^2+s^2]$ 积分即得。以标准高斯的矩母公式取 $s=\sqrt{2c}\,t^{b/2} G$，得到
$$
         \mathbb E_t\left\langle e^{c t^b Y_f^2}\right\rangle_{p,h}
                                  \le 2                               \tag{2}
$$
对足够小的 $c>0$ 一致成立。

给任意固定 $0<\epsilon<1$，以至少 $1-\epsilon$ 的概率，所得同一份 $p$ 满足
$$
 \boxed{\qquad
     \sup_{|g_x|\le f_x}
       \left\|\sum_x g_x\cdot
           (s_x-\langle s_x\rangle_{p,h})\right\|_{2k,p,h}
                  \le C_\epsilon \sqrt k\,t^{-b/2}
                          \quad(k\ge1).
 \qquad}                                                            \tag{3}
$$
$s_x$ 已含剩余振幅，$g_x$ 是任意二维实向量。先用 (2) 及 Markov 在一个事件上取到所有 $Y_f$ 矩的此上界。对任意测试，再由 Jensen 换成两独立同态副本差。用[先折叠后配方向](../../../ising-to-o-n/work/xy-cft/arm/axis.md#先折叠后配方向)，副本差在各处均为旋转九十度后的同类外腿，把所有方向换为横轴并把权放大到 $f_x$ 只增大偶矩。展开后每对单位方向的内积绝对值至多一，且余下纵场腿在折叠图的第一轴上，所以比较适用于不共线的实向量。最后三角不等式只损失因子二。这里的上确界是**范数的上确界**，未给自旋实现后再选符号。

另有撤场版本。在所得图上令 $m^p_f=\langle X_f\rangle_{p,h}$，则
$$
       \sup_{|g_x|\le f_x}
          \left\|\sum_x g_x\cdot s_x\right\|_{2k,p,0}
                    \le m_f^p+C_\epsilon\sqrt k\,t^{-b/2} .          \tag{4}
$$
确实撤场实配对的相应矩至多是同轴 $X_f$ 的矩，加回非负场后后者由 Ginibre 只增，接 (3) 即可。

## 两个用法

* 在[非高斯原格母步](orthogonal.md#单窗的临界结果)，对整张中面的概率除以 $a_R$ 后取 $f$，取 $t=c_0T^{1-\theta}$。同一份只用了 $O(T)$ 条普通桥的余图可有 $T^p\ge T/2$，同时在 (3) 中得到 $C\sqrt k\,T^{-\delta/2}$。取 $c_0$ 充分小、固定小的 $\epsilon$，按[曲率和路数界 (1)、(4)](orthogonal.md#抽取与角代价)及并界即可。没有把中心化后的结论当作磁化本身的上界。
* 在[磁化半径多窗 (6)](orthogonal.md#逐块抽取)上，每步试验的成功条件可换成 (3) 对全部 $k$ 成立，同时该窗 $K_h^p(f_i,f_i)\le C t^{-b}$。成功概率仍至少一半。取 $\kappa=\alpha/(2+\alpha)$。经该文分块得到 $m_{p,h}(f_i)\le C(t^{-b\kappa/2}+s^{-\alpha/2})$。在这一刻用 (4)，以后沿全部削弱按零场矩单调保留，便在最终同一图上对全部窗口得到
$$
         \sup_{|g_x|\le f_i(x)}
             \left\|\sum_x g_x\cdot s_x\right\|_{2k,p,0}
              \le C\left(t^{-b\kappa/2}+s^{-\alpha/2}
                                   +\sqrt k\,t^{-b/2}\right).
$$
  这里 $s$ 是原柱中面磁化所定半径。较高次时只给带 $\sqrt k$ 的上界，常数不随 $k$ 变化。正场中的横向矩也受右边控制，由逐路撤场。需要正场任意方向的中心化版时再按 (3) 的折叠步骤处理。
