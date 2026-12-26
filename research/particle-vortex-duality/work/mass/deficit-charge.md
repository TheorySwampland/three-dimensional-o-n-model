# 用法向反射控制两份有序真空的普通方差差

**研究推导，待复核。** 这一引理只用三维平移、旋转及真空乘子序。两份无散实轴向量真空的协方差乘子为 $F_\nu(|p|)\Pi(p)$，$\Pi$ 横向投影。写 $p=(\omega,k)\in\mathbb R\times\mathbb R^2$，假设
$$
          0\le D(r)=F_c(r)-F_b(r)\le C r .
$$
令 $D_s(r)=sD(r/s)$，对应把流测试换成 $s^{-1}h(\cdot/s)$。记 $Q_s(h)$ 为普通方差差，$N_s(h)$ 为时间镜像的反射配对差，均用此缩放。$N_s$ 不假设非负。**乘子序**并不直接传到任意分离反射配对。

## 判据

对 $h(t,x)=u(t)w(x)e_0$，取任意非负光滑紧支 $u,w$，$\operatorname{supp}u\Subset(0,\infty)$，$e_0$ 为法向。设某个 $a>0$ 满足对每份这样的测试
$$
                  N_s(h)\le C_h\big(s^a+s^{a/2}\sqrt{Q_s(h)}\big)
                                       \quad(s\downarrow0).         \tag{1}
$$
则
$$
         \boxed{\qquad
             \int_1^2 D_s(r)\,dr\le C_a s^a.
                 \qquad}                                           \tag{2}
$$
对 $0<a<4$ 和任何光滑紧支向量窗 $v$，还有 $Q_s(v)=O_v(s^a)$，反射差也如此。只须对下面构造的**一份固定截断**验证 (1)，常数可依赖这份截断。判据特别适用于 $1<a<2$。

## 一份有正相角余量的测试

对上述法向窗，$Q_s(h)$、$N_s(h)$ 分别是以
$$
             \frac{D_s(|p|)}{(2\pi)^3}\,
                 \frac{|k|^2}{|p|^2}|\widehat w(k)|^2
                                                \,d\omega\,d^2k
$$
为测度，积分 $|\widehat u(\omega)|^2$、$\Re(\widehat u(\omega)^2)$。第二式因为轴向量法向分量在时间镜下为偶。选固定非负 $w$，使 $|\widehat w|\ge c_0>0$ 于 $|k|\le2$。先考虑
$$
     u_0(t)=\frac{\mathbf1_{t>0}}{\Gamma(\beta)}t^{\beta-1} e^{-t},
                          \qquad 0<\beta<1/2 .
$$
于是 $\widehat u_0(\omega)=(1-\mathrm i\omega)^{-\beta}$，故
$$
                \Re(\widehat u_0^2)
                    \ge (\cos\pi\beta)|\widehat u_0|^2 .
$$
并不直接把 $u_0$ 代入 (1)。给定任意大 $M$，以一份平滑正时间紧支截断 $u$ 代替，在小端先乘单调从零到一的切口，大端乘单调从一到零的切口。可保证
$$
 \begin{split}
       &|\widehat u|\ge c_1\ \ (|\omega|\le2),\qquad
        \Re(\widehat u^2)\ge c_2|\widehat u|^2
                                      \ \ (|\omega|\le M),\\
       &|\widehat u(\omega)|\le C(1+|\omega|)^{-\beta}
                                      \ \ (\omega\in\mathbb R)
 \end{split}                                                       \tag{3}
$$
其中三个常数可与 $M$ 无关。前两项由 $L^1$ 逼近，取 $c_2=(\cos\pi\beta)/2$。末项在 $|\omega|\ge1$ 时先积 $t\le1/|\omega|$，其余部分一次分部积分，因截断总变差有界且 $u_0$ 单调，费用至多 $C|\omega|^{-1}u_0(1/|\omega|)$。

写 $A(s)=\int_1^2D_s(r)\,dr$。式 (3) 先给 $Q_s(h)\ge c_3 A(s)$，$c_3$ 亦与 $M$ 无关。控制反射式中未取正号的部分，
$$
      c_2Q_s(h)\le N_s(h)
                +C\sum_{l:\,2^{l+1}\ge M} 2^{-2\beta l} A(2^{-l}s).
                                                                    \tag{4}
$$
确实在半径 $r>1$ 上角向积分有
$$
 \int_{\mathbb S^2}|\zeta_\perp|^2
        |\widehat w(r\zeta_\perp)|^2(1+r|\zeta_0|)^{-2\beta}\,d\zeta
                        \le C r^{-4-2\beta}.
$$
在 $|\zeta_0|\le1/2$ 用空间窗快降。其余处改用 $r\zeta_\perp$，面积和法向投影各给 $r^{-2}$。最后在 $r\in[2^l,2^{l+1}]$ 用 $D_s(2^l t)=2^l D_{2^{-l}s}(t)$ 即得 (4)。法向投影的两次幂是这里可以把大频率误差压小的原因。

## 吸收更小的尺度

把 (1) 代入 (4)，用 Young 吸收 $\tfrac12 c_2 Q_s(h)$，结合 $c_3$，得
$$
             A(s)\le C_h' s^a+\sum_l b_l A(2^{-l}s).
$$
取 $M$ 充分大，使求和只有 $l\ge1$ 且 $\sum b_l\le1/2$，然后**固定** $u$。尽管 $C_h'$ 可能很大，它不参与这个选择。按 $D(r)\le Cr$，$A$ 一致有界。迭代右端，余项至多 $2^{-n}\sup A$，故 (2) 成立。

最后在各半径层上用 (2) 与一致界，任意 $v$ 的方差差至多
$$
        C_{v,m}\sum_{l\in\mathbb Z}
             2^{4l}(1+2^l)^{-m}\min(1,(2^{-l}s)^a),
$$
取 $m$ 大即可。因为 $Q_s$ 本身是非负二次型，对反射测试用普通 Cauchy 即给最后结论。未在任一固定有限尺度交换测度序与乘子序。
