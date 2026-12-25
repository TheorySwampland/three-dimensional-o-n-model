# 对改变过的报告律补缝，得到整盒似然比的正幂

**研究推导，待复核。** [无根报告](../../replica/noise.md)与[一访报告](../../replica/visitnoise.md)在薄层留缝时有指数尾，原补缝论证给对数似然的全部固定阶矩。这里直接估计任意改变报告律后的相对熵，得到不留缝的指数尾。无需 $R g_R$ 有正下界，也不用 Wick 反设。

## 临界格点的结论

固定有限 $N\ge3$，用[端点和选态](README.md)。取 $1<\kappa<3/2$ 的可积二荷纪录和以上两文的尺度及几何。两种实验分别为

* 整座定标大盒的真实自旋，按 $\sqrt2/\sqrt{R^3g_R}$ 缩放，允许读全部实色。
* 按 $\mathbb E[X_iZ_iX_f Z_f\mid Y]/I_i^0$ 偏置后的一根实轴，在盒 $D$ 上按相同单位读出，$i\in D$，磁窗有正宏观间隙，详见[停时稿](stopped.md#设定及结论)。

将相应的信号向量记作 $V$，报告为 $\sqrt t V+\xi$，$\xi$ 是独立标准高斯。以 $\gamma$ 表纯噪声，$P_t$ 表对应的报告律，$L_t=dP_t/d\gamma$。每个固定 $T<\infty$ 有 $\eta>0$ 使
$$
 \boxed{\qquad
          \sup_{R,\ 0\le t\le T}\int L_t^{1+\eta}\,d\gamma<\infty .
             \qquad}                                                \tag{1}
$$
第二种实验还对移动根一致。原有[反向超收缩的负矩](../../replica/visitnoise.md#补缝和降精度)继续适用，故以 $L_{i,t},L_{0,t}$ 表同一观测下的一访与原律两种密度，$\rho_i=L_{i,t}/L_{0,t}$，某个 $\eta'>0$ 满足
$$
  \boxed{\qquad
  \sup_{R,i,t\le T}\left[
     \mathbb E_0(\rho_i^{1+\eta'}+\rho_i^{-\eta'})
      +\mathbb E_i(\rho_i^{-1-\eta'}+\rho_i^{\eta'})\right]<\infty.
        \qquad}                                                     \tag{2}
$$
这里 $\mathbb E_i$ 为偏置报告律。确实待积项只有
$L_{i,t}^{1+\eta'}L_{0,t}^{-\eta'}$ 及交换两者的版本，对 $\gamma$ 用 Hölder 即可。无根时可先取整个大盒全部坐标，再用条件 Jensen 删除坐标。

## 一般的补缝引理

考虑一族有限维有界随机向量 $V$，维数及上界都可变。假设下列常数统一。每个 $0<\delta\le\delta_0$ 有一种与实验独立的随机坐标集 $S$，各坐标在 $S$ 的概率至多 $C\delta$。在 $S^c$ 读报告，写其相对于对应纯噪声的对数似然为 $\ell_{*,t}$。要求每种所用留缝方案、每个 $0\le t\le T+1$ 有
$$
       \log\mathbb E_{P_t}\exp(a\ell_{*,t})
                             \le C\delta^{-q},\qquad a,q>0 .          \tag{3}
$$
这里 $a$ 与 $\delta$ 无关。则整份报告满足 (1)。

固定一个向量的律，置 $\ell_t=\log L_t$，定义
$$
        F(t)=\sup_Q
          \frac{\mathbb E_Q\ell_t}{1+D(Q\Vert P_t)} .
$$
$D$ 是相对熵，上确界取对 $P_t$ 相对熵有限的概率律。对每份固定实验，$F$ 在 $[0,T+1]$ 有界，可依赖信号上界。确实熵不等式
$\mathbb E_Q A\le D(Q\Vert P)+\log\mathbb E_P e^A$
及 $\mathbb E_{P_t} e^{\ell_t}=\mathbb E e^{t V\cdot V'}$ 即可，$V'$ 为独立副本。由 (3)，写 $d=D(Q\Vert P_t)$，得
$$
               \mathbb E_Q\ell_{*,t}\le C'(d+\delta^{-q}).            \tag{4}
$$

**补回缺失坐标。** 将 $Q$ 通过报告的密度比提升到含信号和噪声的原概率空间，提升后仍记 $Q$，相对熵仍为 $d$。在给定最终报告下，信号的条件律没有改变。先给出 $S^c$，再连续读
$$
          dO_s=V_S\,ds+dW_s,\qquad 0\le s\le t .
$$
$t>0$ 时最终用 $O_t/\sqrt t$，$t=0$ 平凡。令 $m_s$ 为在原律下给定先前报告及这段历史对 $V_S$ 的预测，$M_t$ 为在原律下给定全部最终报告对 $V$ 的预测。由高斯似然的 Itô 公式，在原空间
$$
 \ell_t-\ell_{*,t}=
     \int_0^t m_s\cdot dW_s+
     \int_0^t\left(m_s\cdot V_S-\tfrac12|m_s|^2\right)ds .
$$
采用包含真实信号的过滤，原律下 $W$ 仍是布朗运动。用系数 $1/2$ 的指数鞅及熵不等式，得到
$$
       \mathbb E_Q\int_0^t m_s\cdot dW_s
                 \le2d+\tfrac14\mathbb E_Q\int_0^t|m_s|^2ds .
$$
第二个积分内的 $V_S$ 在取 $Q$ 期望时可换成 $(M_t)_S$，因为给定最终报告，布朗桥与信号独立，提升只改变最终报告的权。利用
$u\cdot v-|u|^2/4\le|v|^2$ 得
$$
       \boxed{\qquad
       \mathbb E_Q(\ell_t-\ell_{*,t})
                   \le2d+t\,\mathbb E_Q\|(M_t)_S\|^2 .
             \qquad}                                                \tag{5}
$$
至此各留缝方案的右端可以合用**同一个**最终预测及同一个 $Q$，故对 $S$ 平均至多付 $2d+C t\delta\,\mathbb E_Q\|M_t\|^2$。

**多取一份精度。** 在全部坐标再独立读 $\sqrt h V+\xi'$。改变测度仍只按第一份报告，相对于真实联合律的熵仍为 $d$。给定第一份，第二份的 $Q$ 条件均值为 $\sqrt h M_t$。任一概率律相对标准高斯的熵至少为均值平方的一半，故相对于两份纯噪声的联合熵至少为 $h\mathbb E_Q\|M_t\|^2/2$。另一方面把两份正交合成精度 $t+h$ 与一份纯噪声，真实联合律相对纯噪声的对数密度恰为合成报告上的 $\ell_{t+h}$。合成坐标的改变律相对于 $P_{t+h}$ 的熵至多 $d$，因此
$$
     \tfrac h2\mathbb E_Q\|M_t\|^2
               \le d+(1+d)F(t+h) .                                 \tag{6}
$$
这里 $F\ge0$，可取真实律。

合并 (4)–(6)，对 $t+h\le T+1,\ 0<h\le1$，
$$
      F(t)\le C_T\big(1+\delta^{-q}
                      +(\delta/h)(1+F(t+h))\big).
$$
选 $\delta=c_T h$ 使末项系数至多 $1/2$。从 $t\le T$ 出发，先后用 $h_j=c/(1+j)^2$，总和小于一。新添常数之和至多 $C_T\sum 2^{-j}(1+j)^{2q}<\infty$，单份实验上的有界性消去末项。因此 $F(t)\le C_*$ 一致成立。取 $\eta C_*<1$，用密度正比于 $e^{\eta\ell_t}$ 的改变律，得
$$
  \log\mathbb E_{P_t}e^{\eta\ell_t}
        =\eta\mathbb E_Q\ell_t-D(Q\Vert P_t)\le \eta C_* .
$$
这就证明了引理。

## 核对留缝的输入

在[真实薄层](../../replica/noise.md#薄层的对数似然)固定足够小的层宽 $l$，依赖 $T+1$。保留的层数至多 $m_l$，与 $R,\delta$ 无关。每层给定此前各层后对纯噪声的条件密度为 $p_H$，该文的反射平方给
$\mathbb E_{P_t}p_H\le\exp(C_l\delta^{-\kappa})$。用 Hölder 连乘即可得 (3)。在[偏置薄层](../../replica/visitnoise.md#逐层向外时的条件事件)，根层用该文 (3)，随后各层由该文 (4) 有
$$
         P_t(\log p_H>u)\le C_l\exp(C_l\delta^{-\kappa}-u/2).
$$
积分即得 $\mathbb E_{P_t}p_H^{1/4}\le C_l\exp(C_l\delta^{-\kappa})$。所以两种情形均可取 $a=1/(4m_l)$，$q=\kappa$。层间的连续位移使每坐标落入间隙的概率至多 $C\delta$，偏置时根层中心只在宽度 $l/4$ 的区间平移也只付固定倍数。上述估计 对小于一个格距的缝也适用，跨镜距离用 $1+$ 格距计，恰在端面时按镜面点处理。有限多个小盒可用信号上界。这样完成了 (1)。
