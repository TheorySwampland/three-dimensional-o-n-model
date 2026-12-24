# 标量二次型在真对角与宏观对角之间的跳跃

**研究推导，待复核。** 在[四阶尺度平均](../arrival/tangent.md#假设与结论)的三维最近邻零场铁磁球面模型、固定有限 $N\ge2$、偶周期磁化率端点 $\beta_*$ 下，假设 W 与该页 (1)，同一子列取[四阶全式](../arrival/nonzero.md#结论)。采用[三次乘积投影](self.md#结论)的 $P,B,C,c_N>0$，其中 $P(x)=1/(4\pi |x|)$，$B=\tfrac12\Delta |x|^{-2}$，$c_N=u+(N-1)(N+2)v/(2N)$。下面给出与真点的单位长度约束发生冲突所需的精确对角比较。目前没有证出这种比较。

## 三种插入

取 $2^i\le t<2^{i+1}$，固定实色 $b$。普通窗及带星窗为
$$
     X_t^a(q)=\frac1{\sqrt{M_i}\,t^{5/2}}\sum_j q(j/t)s_j^a,\qquad
     Y_t^b(F)=\frac1{\sqrt{M_i}\,t^{1/2}}\sum_j F(j/t)L s_j^b ,
              \qquad L=-\Delta_{\rm lat}.
$$
对真点约定 $X_t^a[x]=\sqrt{t/M_i}\,s_{\lfloor tx\rfloor}^a$。令 $F,H$ 是远离 $x$ 的实光滑紧支窗。取[保留尺度](../arrival/tangent.md#可以略去的尺度) $I'$。对第一、二位置相同的磁插入 $W_t^a$ 置
$$
    \mathcal K_I(W;F,H)
       =\frac1J\sum_{i\in I'}\int_{2^i}^{2^{i+1}}\sum_{a=1}^N
            \operatorname{cum}_4(W_t^a,W_t^a,Y_t^b(F),Y_t^b(H))
                                                       \frac{dt}t .
$$
把 $W_t^a$ 换成 $X_t^a[x]$ 时简写为 $[x]$，用普通窗 $X_t^a(q)$ 时简写为 $q$。令 $q_\epsilon$ 是以 $x$ 为心、支于半径 $\epsilon$ 的光滑非负近似恒等核。则
$$
   \boxed{\begin{aligned}
        \lim_I\mathcal K_I([x];F,H)&=0,\\
        \lim_{\epsilon\downarrow0}\lim_I\mathcal K_I(q_\epsilon;F,H)
            &= 2c_N \langle F P_x,B*(H P_x)\rangle ,
                              \qquad P_x(y)=P(y-x).
   \end{aligned}}                                                    \tag{1}
$$
右端在 $F=H\ne0$ 时严格负，在 $F,H$ 为互离的非零非负窗时严格正。第二种情形可以让两枚星夹住 $x$，且无需 $B$ 在原点的任何约定。两种极限对 $x$ 在固定远离两窗的小盒内再作光滑平均也成立。

## 真点

按单位约束 $\sum_a(s_j^a)^2=1$，任一格点 $j$ 有
$$
   \sum_a\operatorname{cum}_4(X_t^a[x],X_t^a[x],Y_t^b(F),Y_t^b(H))
                  =-2\langle X_t^b[x]Y_t^b(F)\rangle
                       \langle X_t^b[x]Y_t^b(H)\rangle
$$
其中 $j=\lfloor tx\rfloor$。由[二点的单次 Laplace (1)](mono.md#结论)，每个因子为 $O(m_i)$，因为各项系数乘积是 $O(1/M_i)$，只用到与 $2^i$ 可比距离的 $O(2^{3i})$ 个格点。因此 $\sum_{I'}m_i^2=o(J)$ 给出第一行。

## 平滑取点

对固定普通窗 $q$，写 $Q=P*q$。按相对四阶极限及[保留尺度](../arrival/tangent.md#可以略去的尺度)，有
$$
    \lim_I\mathcal K_I(q;F,H)
           =Nu\langle Q^2,B*(F H)\rangle
                      +2c_N\langle F Q,B*(H Q)\rangle .             \tag{2}
$$
这里用到 $\sum_a C_{aa,bb}=Nu$，$\sum_a C_{ab,ab}=c_N$。$q=q_\epsilon$ 时，第二项由两处正距直接取极限，因支撑内 $Q$ 光滑收敛到 $P_x$。第一项用 $Q^2\to P_x^2$ 的局部 $L^1$ 收敛及远端统一 $O(|y|^{-2})$。确实 $P_x\in L^2_{\rm loc}$，而 $B*(FH)$ 在远端为 $O(|y|^{-4})$。按 $\widehat{|x|^{-2}}=2\pi^2/|\xi|$ 及 $\widehat B=-\pi^2|\xi|$ 得
$$
                    B*P_x^2=-\frac{\pi^2}{8}\delta_x .
$$
这也可在 $P_x^2$ 的测试中先用 Plancherel 分频逼近，原点处 $|\xi|^{-1}$ 与 $|\xi|$ 相乘可积，远端有光滑窗的迅速衰减。因此第一项消失。右端的两种符号分别由 $B$ 的乘子及穿孔空间的正核 $|x|^{-4}$ 得到。位置平均只涉及固定光滑窗族的紧集及近似恒等核的统一卷积界。

## 需要的比较

只需对某一份 $F=H\ne0$ 证明
$$
       \liminf_{\epsilon\downarrow0}\liminf_I
                    [\mathcal K_I(q_\epsilon;F,F)
                           -\mathcal K_I([x];F,F)]\ge0              \tag{3}
$$
就能排除所用的尺度假设。对互离非负 $F,H$ 可改成相反不等式。也可以在小盒内平均 $x$。有必要保留此处的 $J$ 单位。仅仅先按 $X$ 的方差单位取得高斯极限，两端都会得零。即使是同一条四阶紧性估计，其固定普通窗上界也不能直接允许 $\epsilon$ 取到格距。
