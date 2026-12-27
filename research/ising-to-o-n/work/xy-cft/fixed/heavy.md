# 在固定几何中读调和余量的重尾

**研究推导，待复核。** 使用[非负平移不变热调和函数](../pairball/affine.md#结论)的假设 (1)，$\langle v,h\rangle=1$，$v$ 为三次单位正底态。写 $W$ 为[保球权](weight.md)，$\psi_{(s,y)}=(2s)^{-3}U_y L_s v$，$s>0$ 为离开真面的距离，$y\in\mathbb R^2$。$S_s=e^{-sH}$，$C_s=e^{-sC}$，$h_a=a^{-3}L_{1/a}h$。本页只在同一份伸缩不动场上比较这些函数。

## 撤掉反演热步

对每个 $L<\infty$ 有
$$
                  \boxed{\quad
       \lim_{a\to\infty}\int_{\{h_a\le a^L W\}}v h_a\,dq=0 .
                      \quad}                                        \tag{1}
$$
这里分母是保持所有保球运动不变的 $W$，不是 $v$。同样对任意固定 $L$，
$$
          \lim_{a\to\infty}
                  \int_{\{h/W\le a^L\}} \psi_{(a,0)}h\,dq=0 .
                                                                    \tag{2}
$$
注意每份未限制的后者积分为 $1/8$。

置 $\xi_a=64 C_1 h_a$ 和 $F_a=\xi_a/v$。有 $\int \xi_a W\,dq=1$，且由[入口密度的任意幂增长 (2)](../pairball/growth.md#结论)，
$$
                      \int_{\{F_a\le a^B\}} v \xi_a\,dq\to0
                                    \qquad(B<\infty).
$$

令 $b_a=h_a\mathbf1_{\{h_a\le a^L W\}}$，则
$$
              64 C_1 b_a\le \xi_a,\qquad
              64 C_1 b_a\le64 a^L W .
$$
第二项使用 $C_1 W\le W$，因为 $S_1 W\le W$，反演保持 $W$ 或将它换到共轭荷的同一权。后一事实也可直接在单位球中对称的体积积分上用镜像。以 $v$ 配对，先在 $W/v>a$ 上用第一项，代价至多 $1/a$，由 $\int \xi_a W=1$ 得到。$F_a\le a^B$ 上仍用第一项，趋零。其余部分用第二项给上界 $64a^{L+1-B}\int v\xi_a$。取 $B>L+1$，得
$$
                         64\langle v,C_1 b_a\rangle\to0 .
$$
由[单轴运动 (4)](../pairball/radial.md#只沿时间轴的有限变换)，$C_1 v=L_{1/2}v/8$，而 $L_2 h_a=h_{a/2}/8$。故左侧正是
$$
                 \int_{\{h_{a/2}\le 8a^L W\}} v h_{a/2}\,dq .
$$
常数可用稍大的固定幂吸收，即得 (1)。再次换元，用 $L_a h_a=a^{-3}h$ 与 $L_a W=W$ 得 (2)。

## 一个固定测试上的必要尾部

令 $\pi$ 为 $[1,\infty)$ 上任意固定概率，置
$$
               B_\pi=8\int_{[1,\infty)}\psi_{(s,0)}\,d\pi(s).
$$
它是严格正的二阶向量，$\|B_\pi\|\le1$，且 $\int h B_\pi=1$。由 (2)，对任意 $L>0$，
$$
       \boxed{\quad
         \liminf_{u\to\infty}
            \frac{\displaystyle\int_{\{h/W>u\}} h B_\pi\,dq}
                 {\pi((u^{1/L},\infty))}\ge1
                  \qquad(\pi\text{ 有无界支撑}).
             \quad}                                                \tag{3}
$$
确实对每个 $s>u^{1/L}$，积分中的高阈值事件包含 $\{h/W>s^L\}$。用 (2) 在全部足够大的 $s$ 上的共同小量即可。各 $s$ 还可沿平面任意平移再作平均，因为 $h,W$ 在物理平移下均不变。公式只用一个固定的 $h/W$，不再在每个高度另换一份密度。

* 对 $d\pi(s)=p s^{-p-1}ds$，$p>0$，该事件的质量比任何固定 $u^{-\delta}$ 都大任意倍。特别 $\int B_\pi h(h/W)^\delta dq=\infty$，每个 $\delta>0$ 均如此。
* 对 $d\pi(s)=ds/[s(1+\log s)^2]$，有
  $$
                  \lim_{u\to\infty} (\log u)
                       \int_{\{h/W>u\}} h B_\pi\,dq=\infty .
  $$
  因而 $\int B_\pi h\log(1+h/W)\,dq=\infty$。

若先将 $h$ 换成[固定对数平滑](../pairball/affine.md#用正底权变换)后的调和函数 $h^{(\epsilon)}$，再将其仍记作 $h$，则 $h_a\le a^\epsilon h$ 对 $a>1$ 成立。因此甚至有
$$
            \lim_{u\to\infty}u^\delta
                    \int_{\{h/W>u\}} v h\,dq=\infty
                                      \qquad(\delta>0).              \tag{4}
$$
在 (1) 中取 $L>\epsilon+\epsilon/\delta$，并置 $u=a^{L-\epsilon}$。事件 $\{h_a/W>a^L\}$ 包含于所问高阈值事件，故质量至少为 $a^{-\epsilon}(1-o(1))$。这里对平滑后的 $h$ 重新使用完整的正入口律和密度增长，未将依概率消失同连续混合直接交换。

## 真面余量的检验

在[无限占据](../pairball/lifetime.md#结论)的记号中，$Y_\infty$ 为 $U_\infty$ 在物理角上的条件平均，$r>0$ 之外取零。若它非零且 $0<\int vY_\infty dq<\infty$，则将它归一所得 $h$ 满足本页假设。记
$$
               \tau(x)=\int_{(0,1]}r^{-1}\,d\lambda_x(r).
$$
由 $Y_\infty\le W\tau$，将 (2) 用于 $Y_\infty$，得到每个 $L>0$ 都有
$$
        \liminf_{s\to\infty}
          \int_{\{\tau>s^L\}} \psi_{(s,0)} W\tau\,dq>0 .            \tag{5}
$$
常数归一仍以增加一次幂吸收。这是一份对**上尾**的要求，允许没有截幅时的积分为无穷。

特别地，若有一列 $s\to\infty$，某个 $\delta>0$ 和 $B<\infty$，使
$$
             \int \psi_{(s,0)} W
                   \int_{(0,1]}r^{-1-\delta}\,d\lambda_x(r)\,dq
                                           \le s^B ,
$$
则 $U_\infty=0$。这份检验不要求预知 $\int vY_\infty$ 有限。事实上先由任何一次有限上界得到 $\langle\psi_{(s,0)},Y_\infty\rangle<\infty$，再用非负热调和性换回 $s=1$ 即可。若非零，对 (5) 取 $L>B/\delta$，Jensen 后右侧测试给出趋零的上界，矛盾。

同理，在上节的对数概率 $\pi$ 下，只须一份
$$
          \int B_\pi W\int_{(0,1]}
                r^{-1}\log(1+1/r)\,d\lambda_x(r)\,dq<\infty .
$$
先用正积分换序得到至少一处有限的 $\langle \psi_{(s,0)},Y_\infty\rangle$，再用 $t\mapsto t\log(1+t)$ 的凸性，得到与 (3) 第二项相反的有限上界。以上均为充分检验。本文未证明这些倒数尾上界，亦未处理在有限时段内未见标记的退出。
