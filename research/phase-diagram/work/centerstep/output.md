# 两块场响应中删掉较大的单点磁化读数

**研究推导，待复核。** 采用[逐点揭示](../fieldpower/reveal.md)的三维齐次偶周期图和实际场强 $h$。以下先在四根内部轴 $X,Y,Z,W$ 上工作，$N\ge4$，在 $L=(X+Z)/\sqrt2$ 上加场。在三分量可对其中一端用同一结论。取四轴以外全部分量作共同资料 $D$，记逐点
$$
        a_i=X_i^2+Y_i^2,\qquad b_i=Z_i^2+W_i^2=d_i-a_i.
$$
给定 $D$ 和 $a$ 后两份角图独立。写
$$
 \begin{aligned}
    x_i&=\mathbb E(X_i\mid D,a),&
       y_i&=\mathbb E(Z_i\mid D,a),&
    f&=\sum_i x_i,\qquad g=\sum_i y_i,\\
    A_{ki}&=\mathbb E((X_i+\mathrm iY_i)^k\mid D,a),&
    B_{ki}&=\mathbb E((Z_i+\mathrm iW_i)^k\mid D,a).
 \end{aligned}
$$
各谐波均乘回实际半径。$x_i,A_{ki}$ 对 $a$ 递增，$y_i,B_{ki}$ 递减，$a$ 在给定 $D$ 后的律满足 FKG 格条件。以下协方差下标 $D$ 只固定 $D$，不再固定部分 $a$。令
$$
        f_r=\sum_i\min(x_i,r),\qquad
        g_r=\sum_i\min(y_i,r),\qquad 0<r\le1.
$$

## 结论

体积为 $n$，$M$ 为真实磁化。则
$$
  \boxed{\quad
   0\le \frac hn\mathbb E\big[
       \operatorname{Cov}_D(f,-g)-\operatorname{Cov}_D(f_r,-g_r)
                    \big]\le C\big[r^{-3}M^2+r^{-8}M^3\big].\quad}    \tag{1}
$$
因此在 $M\downarrow0$ 时固定任意 $1/5<\alpha<1/4$，取 $r=M^\alpha$，有
$$
        M-h M'\le \frac{2h}n\mathbb E
             \operatorname{Cov}_D(f_r,-g_r)+o(M).
$$
这里导数在同一有限图上取。确实两块有场后，$\mathbb E(f\mid D)=\mathbb E(g\mid D)$，这部分的协方差使原来的负协方差变小。再用[均值的纵横分解](../fieldpower/reveal.md#同一处更新的两份读数)即可。没有场强平均的损失。若换成三根轴和一个圆周、一个符号，(1) 中令 $g_r=g$，仍可截去圆周的较大输出。

## 同时旋转场和所有谐波

不动 $D$，将两张图的场强改成 $h\cos\theta,h\sin\theta$。给定 $D$ 后未加场的图有 $O(4)$ 对称性，故 $A_{ki}$ 的总均值正比于 $\cos^k\theta$，常数不读 $\theta$。这是单点的 $k$ 次调和多项式沿场的稳定子作平均，亦可在 $X,Z$ 平面直接旋回，因复源自点积为零。于 $\theta=\pi/4$ 求导，得
$$
     \frac h{\sqrt2}\operatorname{Cov}_D(A_{ki},f-g)
        = k\,\mathbb E(A_{ki}\mid D)
          -\frac h{\sqrt2}\mathbb E(\partial_{h_X}A_{ki}\mid D).
$$
末项中只对固定半径的第一张角图求导，结果由 Ginibre 非负。故
$$
     0\le h\operatorname{Cov}_D(A_{ki},-g)
           \le \sqrt2\, k\,\mathbb E(A_{ki}\mid D).                \tag{2}
$$
这里用 FKG 丢掉了 $\operatorname{Cov}_D(A_{ki},f)$。两个块对调得到 $h\operatorname{Cov}_D(f,B_{ki})$ 的负值的相应上界。去掉 $D$ 后，$\mathbb E A_{ki}$ 及 $\mathbb E B_{ki}$ 等于实际场轴上的 $k$ 次谐波乘 $2^{-k/2}$，均至多 $2^{-k/2}M^k$，由[同号源比较](../anisotropy/harmonic.md#改变场强的两个界)得到。

## 只估计增量

在第一张角图上单独增大任一平方半径，当前读点 $i$ 的实际半径记作 $v$，单位角一、二、三次谐波记作 $X_*,Q,T$。由[角响应的 Cauchy 估计](../fieldpower/increment.md#对单处的角响应求-cauchy-界)及[整数荷下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，
$$
       Q\,dX_*\le X_*\,dQ+\sqrt{dX_*\,dT},
                      \qquad Q\ge X_*^4 .
$$
微分均指这一次半径增加的非负方向导数。用 Young 不等式吸收一半左侧，再乘回 $v$，得到
$$
       v\,dX_*\le 2v X_*^{-3}dQ+v X_*^{-8}dT
          \le 2x_i^{-3}dA_{2i}+x_i^{-8}dA_{3i}.
$$
若本点也在改变，$X_*\,dv\le x_i^{-3}dA_{2i}$，因为 $dA_{2i}\ge2vQ\,dv$。在 $x_i>r$ 处直接用 $r$ 替换两个负幂，在其余位置无需支付。故
$$
             3 r^{-3} A_{2i}+r^{-8} A_{3i}-(x_i-r)_+
$$
逐点递增。上述微分在内区间计算，端点按连续性处理。用 FKG 与 $-g$ 配对，对 $i$ 求和并用 (2)，得到 (1) 中只截 $f$ 的情形。第二块同理，且截过的 $f_r$ 与 $g_r-g$ 的协方差不大于用 $f$ 时的值，完成 (1)。

## 读取点与变化点

在[同阶假设 (1)](../fieldpower/transfer.md#结论)和 $h\asymp M^{11/5}$ 下，(1) 使右侧的两端输出都能截在 $o(M^{1/5})$。当某个半径变化时，截断后只保留 $x_i<r$ 或 $y_i<r$ 的读点对该变化的响应。这不要求被改变半径的位置具有同样的小磁化。例如 $\partial_{a_j}f_r$ 仍可接收来自很大 $x_j$ 的作用。
