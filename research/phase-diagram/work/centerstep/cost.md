# 每对偏移平面间的单向半径平方费用

**研究推导，待复核。** 在三维最近邻模型中固定 $N\ge5$，$\beta>0$ 且 $m_*(\beta)=0$。选内部两个正交平面 $P,Q$。沿[平面交换](../center/exchange.md)在其中一张平面的时间向所有键上给常数偏移 $-\mathrm i t$，记全部平方半径表的真正偏移律为 $\lambda_P,\lambda_Q$，两处均用 $0<t\le1$。记 $D$ 为两平面外的坐标及逐点四轴总半径 $r_i$，令 $R_B$ 表平面 $B$ 的实际半径表。允许同时记下 $D$ 的全部资料。

## 结论

在保持 $D$ 相同的耦合中取下确界，以上标表示偏移在哪张平面，记
$$
     d_t=\inf\frac1V\mathbb E\left[
         \|(R_P^P-R_P^Q)_+\|_2^2+\|(R_Q^Q-R_Q^P)_+\|_2^2\right].
$$
则当各偶周期都趋于无穷，任意固定 $\kappa<1120/2783$ 有
$$
              \boxed{\qquad \limsup_V d_t\le C_\kappa t^\kappa .\qquad}       \tag{1}
$$
特别 $1120/2783>2/5$。这里正部逐点取。这个指数超过直接由一次费用得到的 $5/13$，控制的是半径在原先偏移的平面上向下移动的均方费用。没有将它换成双向均方费用，也没有用它直接替换[角配分比较](../center/exchange.md#角配分的交换)中的一次费用。

## 在共用边缘下加实场

两种偏移的 $D$ 有同一边缘 $\gamma_t$。先按 $\gamma_t$ 取 $D$，在条件四轴图取零偏移、真实场 $h r_i X_i$，$0<h\le1$，$X_i,W_i$ 是 $P$ 内两根坐标，按四轴总半径归一。记新律为 $\nu$，在 $D$ 下的两个单位方向谐波为
$$
       A_i=\langle(X_i+\mathrm i W_i)^2\rangle_D,\qquad
       C_i=\langle(X_i+\mathrm i W_i)^4\rangle_D.
$$
它们都非负，给定 $P$ 半径后用非负键的圆周展开即可。对两种偏移及 $\nu$，$r_i=0$ 的零概率事件都可以略去。

记真实零场全自旋律为 $\mu$。令 $\Delta=V^{-1}D_{\rm KL}(\nu\Vert\mu)$，$H_L(h)=V^{-1}\log\mu\exp(h\sum_i r_i X_i)$。则
$$
          \Delta\le C t^2+\frac hV\nu\sum_i r_i X_i
                    \le C t^2+\tfrac12\big[\Delta+H_L(2h)\big].
$$
第一步分解相对熵。共用边缘的费用由[偏移熵上界](../center/exchange.md#两个不同平面的倾斜)及数据处理得到，条件图加场的对数归一化因子非负。第二步用熵变分。由[各向同性正场的幂 (7)](../center/defer.md#各向同性正场的推论)，可取 $M(h)\le C h^{1/19}$，因此
$$
                  \limsup_V\Delta\le C d,
              \qquad d=t^2+h^{20/19}.                                \tag{2}
$$

固定 $104/5<q<24$。由[易平面压强](../center/sequence.md)及[四次谐波压强 (3)](repeat.md#四次谐波)，对 $d\le1$ 有
$$
    \limsup_V\frac1V\mathbb E_{\gamma_t}\sum_i r_i^2 A_i
             \le C_q d^{4/q},\qquad
    \limsup_V\frac1V\mathbb E_{\gamma_t}\sum_i r_i^4 C_i
             \le C d^{1/3}.                                        \tag{3}
$$
第一式用[同一页的二次谐波分解](repeat.md#四次谐波)取实源 $d^{1-4/q}$，第二式取实源 $d^{2/3}$。此处只用齐次真实场的体压强，故可随各周期长方图的形状取极限，沿任一方向先取无穷时也成立，切缝误差按各边长倒数之和计算。

## 还原第四次矩上的半径

有一致于 $h,t$ 的逐点比较
$$
               \mathbb E_{\gamma_t} r_i^2 C_i
                          \le C\mathbb E_{\gamma_t}r_i^4 C_i .        \tag{4}
$$
先固定 $i$ 以外的 $D$ 及本点四轴外投影的方向，考察 $r=r_i$。按单点先验，$r^2$ 在 $(0,1)$ 上的律为 $\mathrm{Beta}(2,(N-4)/2)$，记 $r$ 的先验为 $\sigma$。在 $\gamma_t$ 中，除以先验后，本点权与某个非负非降函数 $G(r)$ 一致双向可比。确实外部坐标的相邻作用只改动有界因子，剩余四轴的配分展开成 $r$ 的非负幂级数，用偏移平面上的守恒箭头和另一平面的普通守恒箭头即可。

在有实场的四轴条件图中，$C_i$ 关于 $r$ 同样与某个非负非降函数 $U(r)$ 一致双向可比。分子用平面荷展开，分母在删点值的固定倍数内，因为普通实相互作用和真实场有界。两个比较中的常数只用单点总作用和维数。对 $r^2 G(r)U(r)$ 的权，$r\ge1/2$ 的份额至少为 $\sigma([1/2,1])$。在这里 $r^4\ge r^2/4$，故得 (4)。

## 实场旋转及两段单向输运

对给定 $D$，使用[同一场的旋转 (1)、(2)](../center/turn.md#速度的四阶矩)。在该文的插值步骤中保留实际的第四次谐波，单位半径的每点费用上界为
$$
                       C A_i^{2/3} C_i^{1/3} .
$$
这里指两张平面的半径。确实条件速度 $p_i$ 满足所引证明中的 $\mathbb E p_i=A_i\sin\theta\cos\theta$ 及 $\mathbb E[p_i^4/(R^2 S^2)]\le C_i\sin^2\theta\cos^2\theta$，其中 $R,S$ 为单位四轴方向在两个平面的投影长度。对 $p_i/R$ 用该文的 $\mathbb E(p_i/R^2)\le C\mathbb E p_i$ 和 Hölder 即得，另一根同样。实际半径再乘 $r_i$。

在旋转两侧接上[给定 $D$ 的单向输运 (4)](../center/oneway.md#两份真实偏移)，这两段只用各自偏移对零场分割记录的条件熵上界 $CV t^2$，可保留中段上面刚估计的费用。因此
$$
    d_t\le C\left[\frac{t^2}h+
           \frac1V\mathbb E_{\gamma_t}\sum_i
                                 r_i^2 A_i^{2/3} C_i^{1/3}\right].
$$
由 (3)、(4) 和 Hölder，右端上极限至多为
$$
      C_q\left[\frac{t^2}h+
             (t^2+h^{20/19})^{\eta}\right],
              \qquad \eta=\frac8{3q}+\frac19 .
$$
取 $h=t^{2/(1+20\eta/19)}$，幂次为 $40\eta/(19+20\eta)$。$q\downarrow104/5$ 时 $\eta\to28/117$，所得指数趋向 $1120/2783$。因而 (1) 成立，$d>1$ 时只需放大常数处理有界参数区间。
