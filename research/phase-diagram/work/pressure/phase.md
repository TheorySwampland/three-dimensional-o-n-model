# 任意场表上逐点改变场强的相位二阶型

**研究推导，待复核。** 有限各向同性铁磁球面图，固定有限 $N\ge2$。同时给若干场腿 $a$ 正强度 $u_a$，每条落在一个顶点 $i(a)$，作用为 $u_a X_{i(a)}$。腿可重复落在同一点。以 $X_a$ 简记该点的第一分量，$Y_a$ 为正交单位分量。令
$$
 M_a=\langle X_a\rangle,\qquad
 T_{ab}=\langle Y_a Y_b\rangle,\qquad
 H_{ab}=\operatorname{Cov}(X_a,X_b),\qquad
 \mathcal V_u(\phi)=\tfrac12\sum_{a,b}u_a u_b T_{ab}
                                   (\phi_a-\phi_b)^2 .
$$
$\phi$ 为任意实表。各场腿在 $XY$ 平面转角 $s\phi_a$ 时，对数配分在零处的负二阶导就是 $\mathcal V$。

## 结论

改变任一条场腿，有
$$
     \boxed{\qquad
     \left|\partial_{\log u_a}\mathcal V_u(\phi)\right|
          \le \sum_b u_a u_b T_{ab}(\phi_a-\phi_b)^2 .
             \qquad}                                              \tag{1}
$$
特别地，对任意非负场表 $f,g$，容许重叠，背景场为 $u=rf+sg$，$r,s>0$，取
$$
                   C(r,s)=\langle Y_f Y_g\rangle_{rf+sg} .
$$
$Y_f$ 是按 $f$ 权求和的横轴分量。对所有 $c\ge1$，
$$
          \boxed{\qquad
              c^{-2} C(r,s)\le C(cr,s)\le C(r,s),
             \qquad}                                             \tag{2}
$$
且可单独改变 $s$。这将[割上的共同射线单调性](../../../ising-to-o-n/work/infrared/sharpness/ray-cut.md#同向场下横向核的割单调性)扩至两组分别改变。用 (1) 对第一组全部求和，取 $\phi$ 为其中一组腿的指示表，即 $|r\partial_r(rs C)|\le rs C$，得到 (2)。零值由同一微分不等式处理。不能由 (2) 推出任意两个顶点的横向二点关于无关第三个场强不增。

## 齐次实稳定多项式的公式

设 $P(x)$ 为非零、系数非负的实齐次稳定多项式，即各坐标同时在开上半平面时非零。$G=\log P$，所有导数在全一向量计算，记
$$
           m_i=G_i,\quad L_{ij}=-G_{ij},\quad
           C_{ijk}=G_{ijk}/2.
$$
由齐次性 $\sum_j L_{ij}=m_i,\ \sum_k C_{ijk}=L_{ij}$。对**每个固定的 $i$**，矩阵 $C_{ijk}$ 关于 $j,k$ 半正定。确实对实表 $w$，
$$
              z\longmapsto \frac{P_i(z\mathbf1+w)}
                                     {P(z\mathbf1+w)}
$$
在上半平面解析且虚部非正。后一条由固定其余变量后在第 $i$ 个变量取对数导数得到，因该一元多项式的根都不在上半平面。分母关于 $z$ 的根全实，函数在无穷处为 $O(1/z)$。所以各极点均简单且留数非负。将部分分式在无穷远处展开，$z^{-3}$ 系数非负。由齐次性也等于 $\sum_{jk}C_{ijk}w_jw_k$，证毕。

对 $\phi$ 定义
$$
     V(x)=\left.\partial_t^2\log P((x_j e^{t\phi_j})_j)\right|_{t=0}.
$$
直接计算得 $V(\mathbf1)=\sum m_i\phi_i^2-\sum L_{ij}\phi_i\phi_j$。再作一次对数导数有
$$
   \partial_{\log x_i} V(\mathbf1)+\sum_j L_{ij}(\phi_i-\phi_j)^2
             =2\sum_{jk} C_{ijk}(\phi_j-\phi_i)(\phi_k-\phi_i)
             \ge0 .                                                \tag{3}
$$
这里 $\partial_{\log x_i}$ 指 $x_i\partial_{x_i}$。取不小于各坐标次数的整数 $d_i$，换成
$$
            P^*(x)=\prod_i x_i^{d_i} P((1/x_i)_i).
$$
它仍齐次实稳定，因为倒数将上半平面送到下半平面。$V^*(x)=V(1/x)$，而 $L_{ij}^*=L_{ij}$ 对 $i\ne j$ 成立。因此 (3) 同时控制两侧，
$$
       |\partial_{\log x_i} V(\mathbf1)|
                     \le \sum_j L_{ij}(\phi_i-\phi_j)^2 .          \tag{4}
$$
各变量独立乘正数就允许在任意正表上使用。此时 $L_{ij}$ 应带因子 $x_i x_j$。

## 两类荷源

写 $z_i=X_i+\mathrm iY_i$，把同一条腿的场先分成 $p_a z_{i(a)}+q_a\bar z_{i(a)}$，两系数均为 $u_a/2$。用[平面荷的实稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)。把落在同一点的各腿相加只作非负线性代换。对每个逼近多项式 $Z(p,q)$，取
$$
             P(x,y)=\prod_a y_a^{d_a}
                        Z((u_a x_a/2)_a,(u_a/(2y_a))_a)
$$
为齐次实稳定多项式。确实每项两类总次数相等，$x$ 和 $1/y$ 的虚部相反，按相反角旋转回两类右半平面即得无零性。亦见[实稳定核的同一反演](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md#平面荷与普通实稳定性)。在 $x,y$ 的同一条腿都用相同 $\phi_a$，则 $V$ 正好测量把 $p,q$ 乘相反指数的二阶对数导数。乘在前面的单项式不贡献。送逼近极限，$V(\mathbf1,\mathbf1)=\mathcal V_u(\phi)$。

改变 $u_a$ 相当于对 $\log x_a$ 和 $\log y_a$ 取导数之差。用 (4)，取两份上界的和。固定 $a\ne b$，从两组各取一变量的四种 $L$ 相加，极限中恰为 $u_a u_b T_{ab}$。事实上两份同类给 $u_a u_b(T_{ab}-H_{ab})/2$，两份异类给 $u_a u_b(T_{ab}+H_{ab})/2$。也可直接把两类变量一起乘 $e^{t\phi}$，读出不同腿上的混合 Hessian。所有导数都在真实正配分附近，故可传极限，得到 (1)。

## 体压强中的一个用途

三维最近邻，$m=0$。令 $B$ 为任意有限非空集合，$L_B(h)$ 为[局部增压](fill.md)，$\theta_h(B)$ 为同文的出盒概率，$M=M(h)$，$\chi=M/h$。有只用**同向**实场的估计
$$
     \boxed{\quad
     0\le P_\beta(h)-L_B(h)
       \le\int_0^h dt\int_0^t ds\
             \min\{\chi(s)\theta_s(B),\,
                   (t/s)^2\chi(t)\theta_t(B)\}.
               \quad}                                             \tag{5}
$$
在大偶周期图上取 $f=\mathbf1_B,\ g=\mathbf1_{B^c}$，先看场 $tf+sg$。把 $s$ 从零升至 $t$ 时，$X_f$ 的均值导数绝对值至多 $C(t,s)$，用[纵横协方差比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。由 (2)，
$$
           C(t,s)\le\min\{C(s,s),(t/s)^2 C(t,t)\}.
$$
先固定 $0<\eta<t$ 从 $\eta$ 到 $t$ 积分，取体极限。两齐次场的右端收敛，除以 $|B|$ 就是 (5) 中的量，因行和用 Ward 公式计算。左端 $tf+\eta g$ 是在齐次 $\eta$ 上的有限倾斜，$\eta\downarrow0$ 时用 $m=0$ 下的唯一零场平移不变态再作同一倾斜的极限，得到只在 $B$ 加场的自旋平均。最后对 $t$ 积分，得 (5)。右侧收敛对 $N\ge3$ 可用[未磁化点弱幂](../anisotropy/combine.md)，低分量亦可用[两组场的角度界](fill.md#三四分量的两组场)直接比较压力。

(5) 允许用实际的出盒率随场变化来估算误差。它尚不能单用 $\theta_h(B)$ 控制 $s\ll h$ 的部分。尤其未证明 $\mathcal V$ 本身随每条腿增强而不减。

## 下界中的平方项

写 $E_a=\sum_b u_a u_b T_{ab}(\phi_a-\phi_b)^2$。保留 (3) 的一部分还可得
$$
    \boxed{\quad
       \partial_{\log u_a}\mathcal V_u(\phi)+E_a
          \ge \frac{2u_a}{M_a}
                    \left(\sum_b u_b T_{ab}(\phi_a-\phi_b)\right)^2 .
        \quad}                                                       \tag{6}
$$
确实对 (3) 右端的半正定型和全一向量用 Cauchy，得下界
$$
                    \frac2{m_i}\left(
                       \sum_j L_{ij}(\phi_j-\phi_i)\right)^2 .
$$
这里先取 $i$ 为 $a$ 的第一类变量，$m_i$ 的极限为 $u_a M_a/2$，$\sum_j L_{ij}(\phi_j-\phi_i)$ 的极限为 $u_a\sum_b u_b T_{ab}(\phi_b-\phi_a)/2$。在真实配分中，$\log x_a$、$\log y_a$ 对 $V$ 的两项导数反号，因为交换两类源会把相位速度全体反号，二阶型不变，而第二类已取倒数。故第一类对数导数的两倍就是场强导数。$E_a$ 在第一类中恰出现一半，得 (6)。

例如取 $\phi$ 为第一组腿的指示表，$D=rsC(r,s)$，$L=\langle X_f\rangle$。对第一组在 (6) 再用 Cauchy 得
$$
      r\partial_r D+D\ge 2 D^2/(r L),
             \qquad
          0\le-\partial_r\log C(r,s)
               \le\frac{2T[f,f]}{L}\quad(C(r,s)>0) .
$$
第二式用 $L=rT[f,f]+s C$，$T[f,f]=\langle Y_f^2\rangle$ 仍在场 $rf+sg$。故在由另一组场主导磁化时，(2) 的下界可作改善。

## 三维位移出盒率

设 $N\ge3$，取[局部场误差](fill.md)的 $E_h(\epsilon),\theta=\theta_h(B)$。由 (5) 还有
$$
   \boxed{\quad
   0\le 1-\frac{L_B(h)}{P_\beta(h)}
         \lesssim E_h(\epsilon)+
              \sqrt\theta\int_\epsilon^1
                    \sqrt{\frac{M(sh)}{M(h)}}\,\frac{ds}{s^{3/2}}
         \lesssim E_h(\epsilon)+\sqrt{\theta/\epsilon}.
        \quad}                                                     \tag{7}
$$
这去掉了该文 (1) 的对数。事实上 $s\le\epsilon h$ 的部分在 (5) 用第一项。其余用两项取小，在第二项再连用两次 (2)，得
$$
       \chi(t)\theta_t(B)\le (h/t)^4\chi(h)\theta_h(B) .
$$
将积分变量改成 $sh,th$，在 $\epsilon\le s\le t\le1$ 的部分除以 $hM(h)$ 后至多
$$
       \int_\epsilon^1ds \int_s^1 dt\,
           \min\left\{\frac{M(sh)}{sM(h)},\frac{\theta}{s^2t^2}\right\}.
$$
内层放到 $(0,\infty)$，直接积分给 (7)。

例如正场磁化满足 $M(sh)\le C s^\alpha M(h)$，$0<s<1$、$0<\alpha<1$，则取 $\epsilon=\theta^{1/(1+\alpha)}$ 有
$$
               1-L_B(h)/P_\beta(h)\lesssim_{\alpha,C}
                       \theta^{\alpha/(1+\alpha)}.
$$
若右侧大于固定常数则直接用一。特别在正场相关体积有界的温度，见[纵向响应不退化](fill.md#结论)，边长为 $b(hM)^{-1/3}$ 的立方盒给相对误差 $O_\beta(b^{-\alpha/(1+\alpha)})$。
