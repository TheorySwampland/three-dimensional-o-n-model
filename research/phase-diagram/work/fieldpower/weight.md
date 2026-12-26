# 在整条桥上保留横向二点的正幂

研究推导，待复核。取[区间递推](interval.md)的同阶序列，$u=M^{1/5}$，$h\asymp u^{11}$，$N\ge3$。令 $m_{pq},Q_{pq}$ 如[所有区间的最大值](maximum.md)，写
$$
             g_{pq}=G_{x_p x_q}/M^2,\qquad
             d_{pq}=m_{pq}^2-m_{p,q-e}^2,\qquad
             e=\operatorname{sign}(q-p).
$$
下面的和均对 $p\ne q$，两种方向都包括在内。有
$$
       \boxed{\qquad
        \mathbb E_\sigma\sum_{p,q}(1+g_{pq})^{1/55}
              (m_{pq}^4-m_{p,q-e}^4)\le C .
                   \qquad}                                        \tag{1}
$$
这次不需对 $m_{pq}/u$ 限制在某个固定区间。再令
$$
                   H_{pq}=(1+g_{pq})^{6/5}\frac{Q_{qp}}{m_{qp}^4}.
$$
它是从[混合增量的估计](../pressure/interval.md#结论)换成只用 $m^2$ 的闭区间平方和时要多付的因子。对任意 $K\ge1$，
$$
 \boxed{\qquad
    \mathbb E_\sigma\left[\sum_p
          \left(\sum_{q:H_{pq}>K,\ x_q\ne x_p}d_{pq}\right)^2\right]^{1/2}
                         \le C K^{-1/802}.
             \qquad}                                               \tag{2}
$$
其余项在 $x_p\ne x_q$ 时有
$\mathbb E_\sigma\sum_{H_{pq}\le K} d_{pq}^2/m_{qp}^4\le C K$。这两式的损失阶数仍不足以用[交替递推](closed.md#同一对编号的两次使用)排除同阶序列。

## 不先指定磁化水平

先取正向 $q>p$，$i=x_p$、$j=x_q$。按[顺序释放](bridge.md#相反的释放顺序)，记当前平方半径为 $a$，$r_l=\sqrt{a_l}$，$x=m_i(a)$。把沿每一段的正增量 $d(x^4)$ 在 (1) 的桥概率下求和，所得有限测度写成 $\mathcal D$。对仅看当前半径和位移的非负测试 $f$，由[逐段积分](../pressure/interval.md#对全体区间求和)和平移，
$$
        \int f\,d\mathcal D\le
          \frac{8}{hM}\sum_j P_i^\circ
                  \big(w_j T_{ij} x^3 \partial_j x\, f\big).
$$
这里有不等号是因右边多计了零步段。若限制在 $j\ne i$ 就是等号。仍用[单位圆记号](volume.md#条件角上的四个读数)，$X=x/r_i$，$Y=m_j/r_j$，$U=C_{0,1}$，$W=C_{1,2}$，$A=C_{2,0}$。令
$$
                  R=\frac{C_{1,-1}}{X^3 U}.
$$
仅在 $i\ne j$ 时使用这个比值。关键有
$$
          \int\big(1+u/x+\mathbf1_{\{i\ne j\}}R\big)\,d\mathcal D
                      \le C .                                     \tag{3}
$$
第一项是[端点总量](interval.md#端点读数)。第二项至多为终值 $m_{p,n}^3$ 之和的期望乘 $4u/3$，用[访问公式](bridge.md#两个方向上的总量)及 $m_i^4\le Q_i$，上界为 $C u M^3/(hM)$。

由[带一枚末端的读数](transfer.md#在转动公式里保留一枚末端)和同号比较，
$$
          R\le \frac{A Y}{X^3 U}
                     +\frac{4 L_2(i,j)}{r_i^2 r_j X^3 U}
                \le \frac{Q_i}{x^4}
                        +\frac{2 L_2(i,j)}{T_{ij} x^3}.
$$
用到了 $U\ge X Y$。第一项按 $\mathcal D$ 积分即沿路累加 $4 Q_i\,d\log m_i$。在 $m_i\le2u$ 用[连续截断式 (3)](maximum.md#沿激活过程积分)，剩余部分至多为
$$
              4\sum_p Q_{p,n}\log_+(m_{p,n}/u).
$$
以 $\log_+ z\le z$ 和 $m_{p,n}\le Q_{p,n}^{1/4}$ 上估，再用 $\mathbb E_\sigma\sum_p Q_{p,n}\le C$ 和 $\mathbb E_\sigma\sum_p Q_{p,n}^2\le C u^4$ 内插。第二项按 $\mathcal D$ 积分后用 $k=2$、$F=x$ 的[末端转动 (5)](transfer.md#在转动公式里保留一枚末端)，上界为
$$
             \frac{C}{hM} P_i^\circ(A_i m_i)
                    \le C M^{16/5}/(hM).
$$
这里 $A_i=a_i Q_i$ 是带半径的二次谐波。末步用 $m_i A_i\le A_i^{4/5} C_3(i)^{1/5}$ 和[投影矩界](prefix.md#前缀测度)。这证明 (3)。

## 八行乘积中的参数

以 $G_2(i,j)m_j\ge x^2 U_j^2$ 的单位圆版本，即 $C_{1,-1}Y\ge X^2 U^2$，得到 $U\le R X Y$。在[八次双角比较](volume.md#八次双角比较)的未代入式
$$
      U^{10} C_{1,-1}^{25}
           C_{1,-2}^{11}C_{4,2}^{4}C_{5,2}^{5}C_{5,3}^{5}
                 \ge X^{41}Y^{60} W^{25} A^{56}
$$
中取 $C_{1,-1}=R X^3 U$，$Y\ge U/(R X)$，$A\ge X^4$。从而
$$
       (UW)^{25}\le R^{85} X^{-130}
                C_{1,-2}^{11}C_{4,2}^{4}C_{5,2}^{5}C_{5,3}^{5}.
$$
因此在 $i\ne j$，由[角半径速度式 (4)](volume.md#条件角上的四个读数)有
$$
    R^{-17/5}(x/u)^{11/5}
            T_{ij} x^3\partial_j x
       \le \frac{C u^{-11/5}}{r_j}
             \left(C_{1,-2}^{11}C_{4,2}^{4}C_{5,2}^{5}
                                    C_{5,3}^{5}\right)^{1/25}.
$$
在同一处 $d$ 用[四个带路径的平均](volume.md#四个带正交补路径的平均)和 Hölder，$P_i^\circ\le P_i$ 且 $P_i(1)\asymp M$，给出
$$
   \int_{\{j=d\}} R^{-17/5}(x/u)^{11/5}\,d\mathcal D
           \le C u^{16}(1+G_{id}/M^2)^{22/25}.
$$
事件 $\{j=d\}$ 指对每个起点取这同一位移。写 $g=G_{ij}/M^2$，在 $g\ge1$ 处乘 $g^{3/25}$ 求和，$u^{16}s/M^2\asymp1$，因此
$$
      \int_{\{g\ge1,\ i\ne j\}}
            g^{3/25} R^{-17/5}(x/u)^{11/5}\,d\mathcal D\le C .
$$
与 (3) 的 $R$、$u/x$ 两项依次取 $5/33,17/33,11/33$ 次幂使用 Hölder，留下 $g^{1/55}$。在 $g<1$ 处直接用 (3)。位移零的单独费用在求和 $m^4$ 增量时至多 $C u^4$，见[附近的全部释放](interval.md#附近的全部释放)中对 $Z^2$ 的计算，故即使乘 $C u^{-10/55}$ 仍可用。反向同理，这就证明 (1)。

## 同时删去两类项

对 $1+g>L$，由 (1) 和[单行增量的平方](interval.md#附近的全部释放)，(2) 的左侧贡献至多 $C L^{-1/110}$。剩余部分 $H>K$ 蕴含 $Q_{qp}/m_{qp}^4>K/L^{6/5}$，用[反向谐波输入 (5)](maximum.md#对混合增量的作用)，贡献至多
$$
                    C L^{3/5}(K/L^{6/5})^{-1/10}
                         = C L^{18/25}K^{-1/10}.
$$
取 $L=K^{55/401}$ 即得 (2)，对有界 $K$ 可按总量单独处理。混合增量只用于不同物理点，故 (2) 中排除了零位移。若要同时舍去零位移项，右侧再加 $C u^2$ 即可。
