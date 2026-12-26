# 四根轴已排除整核饱和

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge4$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限，假定 W，取可积二荷纪录的磁链共同子列。则
$$
                       \boxed{\quad K\not\equiv4\alpha^2G^2.\quad}  \tag{1}
$$
[五根轴证明](pressure.md)中用于抬高磁预测的被动轴可以省去。这里取 $N=4$，其它分量已由该页覆盖。仍未排除三根轴的整核饱和，也没有排除非零而未饱和的余项。

## 按未去迹场改色

反设饱和。取主动轴 $n,c,d$ 和仅有的一根被动轴 $a$。使用[单轴恢复](solo.md)的 $A_a=Q_a+H_a$ 和[解除隔面的条件矩 (4)](slice.md#解除支撑条件)。在分面两侧用[保留触面 (1)](hit.md#结论)的 $x,h,g,J_v,T_v,h_*$，$x$ 位于严格正侧，$v\ge0$ 非零、光滑紧支在严格负侧。$B=\sqrt v G\sqrt v$，$0<t<1/(\alpha\|B\|)$，$\mathbb E_t$ 表按 $e^{tA_a(v)}$ 归一换权。于是
$$
    \frac2\alpha\,\mathbb E_t H_a(x)
        \ \ge\
       \frac{J_v^2}{T_v}(e^{2\alpha t T_v/J_v}-1)
                     -\frac{\alpha t J_v}{1-\alpha t\|B\|}.
                                                                    \tag{2}
$$
说明[改色与磁压强 (3)–(6)](pressure.md#一枚圈改到指定颜色)中条件矩的用法。由[单色场与无色表 (5)](solo.md#中心和的凸组合)，改变一枚圈为主动三色之一时 $A_a(v)$ 有同一数值 $Y_\gamma$，改为 $a$ 时为 $Y_\gamma+L_\gamma(v)$。取
$$
       U=nn^\top-cc^\top,\qquad S=nn^\top+cc^\top-2dd^\top .
$$
在开正侧先放概率窗 $u$，记 $l_\gamma=L_\gamma(u)$、$\ell_\gamma=L_\gamma(v)$。按圈颜色求和，有
$$
 \begin{aligned}
  \mathbb E[D_U(u)D_U(v)e^{tA_a(v)}]
              &=\tfrac2N\mathbb E\sum_\gamma l_\gamma\ell_\gamma
                                                       e^{tY_\gamma},\\
  \mathbb E[D_U(u)D_U(v)D_S(v)e^{tA_a(v)}]
              &=\tfrac2N\mathbb E\sum_\gamma l_\gamma\ell_\gamma^2
                                                       e^{tY_\gamma}.
 \end{aligned}
$$
因为每枚被标圈必须是主动颜色，$A_a$ 对这些主动颜色的选择不变，出现单标记的项为零。可先对指数作有界截断，张量和按编号截断再由独立颜色中心和的高矩放开，最后对指数用稍大剂量的可积性。左侧除以配分恰为 $2\alpha^2 J,4\alpha^3 T$，$J,T$ 分别为 $J_v,T_v$ 对 $u$ 的平均，用上述[条件矩的原张量版本](slice.md#解除支撑条件)。因此两份删圈和正是改色证明所需的值。对 $\mathbb E_t(A_a-A_n)(u)$ 用相同的 Jensen 不等式，再用另色条件中心及磁平方的预解式上界，令 $u$ 收缩到 $x$ 即得 (2)。

## 压低被动轴的磁预测

另取非负有界测试 $\Psi$ 只读负侧 $H_a$，且 $\mathbb E\Psi>0$，在格点上用负侧的 $a$ 分量实现。取 $L>0$，$f$ 为负侧非负光滑紧支非零窗，用
$$
              F=\Psi\,e^{-L X_a(f)^2}
$$
代入[触面不等式 (6)](hit.md#用两三枚标记收费)。这里 (3)–(6) 在四轴上原样有效，因为主动色仍有三根，$F$ 只需被动色。另一枚负侧非负非零窗 $w$ 用来标记触面。按[条件矩 (4)](slice.md#解除支撑条件)的原张量版本和跨面平滑，
$$
      R_1\to \alpha^2 J_w\mathbb E F,\qquad
      R_2\to 2\alpha^3 T_w\mathbb E F .
$$
所有读数先固定负侧有界连续近似，送热力学极限和格距，再改善近似。

写 $m$ 为真面给出的磁预测，格点上用对应的 $m_R$。令 $v_\Pi$ 为 $a$ 到 $m_R^\perp$ 的正射影的归一化，射影为零时取任意可测垂直单位向量，极限中此例外事件为零测。记 $v(m)$ 为极限选择。按[余预测配对 (3)](../onset/reflection.md#一项可观测的差)，磁项给 $-\alpha\mathbb E[F m_n^2]/2=-\alpha h\mathbb E F/2$。余项的配对只留下
$$
      p_L\,\frac{\mathbb E[\Psi H_a(x)]}{\mathbb E\Psi},
      \qquad
      p_L=\frac{\mathbb E[(a\cdot v(m))^2 e^{-L X_a(f)^2}]}
                   {\mathbb E e^{-L X_a(f)^2}},
$$
这里已除以 $\mathbb E F$。确实，对三个主动轴的反射使非对角配对为零，另色 $H_b$ 的配对也为零。因 $H_a$ 只读负侧余项，磁因子可以单独平均。于是 (6) 除以 $\mathbb E F$ 并对 $w$ 取上确界后给
$$
             p_L\,\frac{2\mathbb E[\Psi H_a(x)]}{\alpha\mathbb E\Psi}
                                  \le h-h_* .                       \tag{3}
$$

按磁因子换权后，$m$ 是中心高斯，主动三轴的方差仍为 $h$，另一个方差变为
$$
         h-\frac{2L(\int g f)^2}{1+2L G(f,f)} .
$$
所以 $q=h_*/h\in(0,1]$，且可以先送 $L\to\infty$ 再选 $f$ 使这份方差趋于 $h(1-q)$。记 $B_0$ 为均匀四维单位向量在一根轴上的坐标平方。利用 $(a\cdot v(m))^2=1-(m\cdot a)^2/|m|^2$，得
$$
      p_L\longrightarrow p=\mathbb E\frac{1-B_0}{1-q B_0}
          \ge \mathbb E[(1-B_0)(1+q B_0)]=\tfrac34+\tfrac q8 .
$$
取 $\Psi=e^{tH_a(v)}$，先截断再按负侧二阶范数放开，利用[单色指数矩](slice.md#解除支撑条件)及正侧预测的二阶上界。所以上式的 $p$ 满足
$$
                    p\,\frac2\alpha\mathbb E_t H_a(x)\le h-h_* .    \tag{4}
$$
这里 $e^{tA_a(v)}$ 的磁因子已由独立性约去。

## 常数

在 (2) 中取 $\alpha t=3/5$ 和[等势逼近 (8)](pressure.md#选取势)，使 $J_v,T_v\to h_*$ 且 $\limsup\|B\|\le1$。结合 (4)，
$$
     1\ge q\left[1+\left(\tfrac34+\tfrac q8\right)
                                  (e^{6/5}-\tfrac52)\right] .
$$
若 $q\ge3/5$ 则右边大于一，直接用 $e^{6/5}>3.32$ 即可。因此每个正侧点都须有 $h_*<3h/5$。

最后按[尺度平均](pressure.md#尺度平均排除-2)把该处的 $\mathrm e-1$ 换为 $5/3$，得到
$$
   \frac53\frac{263}{288}
       \le \frac{72\cdot2^{-3/2}}{(3/2)(5/2)(9/2)} .
$$
左边大于 $1.52$，右边小于 $1.51$，矛盾。故 (1) 成立。
