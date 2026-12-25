# 只用一窗的四阶亏损控制另一窗

**研究推导，待复核。** 有限铁磁单位球面图，任意整数 $N\ge2$，零场。无度数及边强限制。两窗 $f,u$ 只须非负，可以相隔任意远。写
$$
   z=s^1+\mathrm i s^2,\quad X=\sqrt2 s^1,\quad
   G(f,u)=\langle z_f\bar z_u\rangle=\langle X_fX_u\rangle,\quad
   D(f)=G(f,f)^2-\langle X_f^4\rangle/3 .
$$
本页的 $D$ **未除方差平方**。主要结论为
$$
 \boxed{\quad 0\le B_f(u):=G(f,u)^2-\tfrac12\langle z_u^2\bar z_f^2\rangle
                  \le C\,G(u,u)\sqrt{D(f)} .\quad}                  \tag{1}
$$
可取 $C=51$。由旋转不变性 $B_f(f)=D(f)$。这里特意允许 $u$ 在 $f$ 外，不要求 $u$ 有小亏损。证明还给出任意固定非负体窗都可检测非 Wick 子列的定量版本。

## 两种荷源独立变化

记
$$
   Z(p,q)=\langle\exp(z_p+\bar z_q)\rangle,\qquad L=\log Z,\qquad
   p,q\ge0 .
$$
用 $p_v,q_v$ 标相应方向导数。先记录两个不等式。第一个在 $p$ 组内比较二、三阶导数。置 $H(v,w)=-L_{p_vp_w}$，$H(v)=H(v,v)$。有
$$
 H\succeq0,\qquad 0\le L_{p_vp_vp_w}
                 \le 6H(v)\sqrt{H(w)}\quad(v\text{ 实},\ w\ge0).
                                                                    \tag{2}
$$
半正定性与三阶下界正是[三阶符号](../../traceaxis/pole.md#一个带任意纵向背景的三阶符号)，该处齐次多项式的证明允许两组独立正源。为看上界，在[平面荷的逼近](../../../continuity/cone-source.md#平面荷的逼近系数)中把 $q$ 反演并清分母，得非负系数齐次实稳定多项式。在严格正点沿任意实方向 $v$ 只动第一组，自变量为 $t$ 的限制式只有实根。确实由齐次性，复根 $t$ 将导致沿正点方向、以 $v$ 为起点的复根 $1/t$。将归一化多项式写成 $\prod_j(1+\lambda_j t)$，则
$$
       |L_{p_vp_vp_v}|\le 2\sum_j|\lambda_j|^3\le 2 H(v)^{3/2}.
$$
清分母因子对这些导数无贡献。过紧一致极限及正源边界，仍成立。将 $v,w$ 分别按 $H$ 范数归一，记三次型为 $T$，用
$6T(v,v,w)=T(v+w)-T(v-w)-2T(w)$ 和三角不等式得 (2)。退化时先用 $H+\epsilon I$ 归一再送 $\epsilon\downarrow0$。

第二个不等式需要动相反的一组。置 $J=-L_{q_u q_u}(p,q)$，$C_*=L_{p_u q_u}(p,q)$。有
$$
   L_{p_u}(p,q+s u)-L_{p_u}(p,q)
          \ \ge\ \frac{s C_*}{1+s\sqrt J},\qquad C_*\ge0,\quad s\ge0 .
                                                                    \tag{3}
$$
具体地，在同一稳定逼近 $Z_n$ 上，$Z_n(p+r u,q+s u)$ 对 $\Im r>0,\Im s<0$ 无零。反演第二组后两组都在上半平面，未动的实坐标用边界特化，常数项正。也可先把 $p,q,u$ 换成严格正向量。令
$$
    M_n(s)=\left.\partial_r\log Z_n(p+r u,q+s u)\right|_{r=0} .
$$
分母 $Z_n(p,q+s u)$ 仅有负实根，来自稳定性、实系数和非负系数。$\Im s<0$ 时把 $r$ 的根逐一代入对数导数得 $\Im M_n(s)\le0$。因此
$$
       M_n(s)=c_0+c_1s-\sum_j\frac{c_j'}{s+\alpha_j},
              \qquad c_1,c_j'\ge0,\quad \alpha_j>0 .
$$
这是在每个极点及无穷远沿下半平面各射线检查虚部符号，排除高阶极点及高次多项式部分的结果。每个极点出自分母，故
$\alpha_j^{-1}\le\sqrt{-\partial_s^2\log Z_n(p,q+s u)|_{s=0}}$。
各极点项的增量是其原点导数乘 $s/(1+s/\alpha_j)$。逐项相加再过极限给 (3)。这里极点的距离用二阶导数控制，若改用一阶导数，后面的吸收会有损失。

## 把二阶亏损移到实场再移回

令 $a\ge0$，在 $(p,q)=(a f,f)$ 读
$$
    A(a)=H(f),\qquad B(a)=H(u),\qquad
    m(a)=L_{p_u}(a f,f).
$$
总荷配平直接给 $A(0)=D(f)$，$B(0)=B_f(u)$，$m(0)=G(f,u)$。由 (2)，$A,B$ 不增。令 $\delta=\sqrt{D(f)}$，则
$$
 \begin{aligned}
     B(0)e^{-6a\delta}&\le B(a)\le B(0),\\
     0\le G(f,u)-m(a)&\le a\delta\sqrt{B(0)} .
 \end{aligned}                                                       \tag{4}
$$
第一行由 $B'\ge-6\delta B$。第二行是同号偏导负相关与 $H$ 的 Cauchy。一般地
$L_{p_u}(p,q')\le L_{p_u}(0,q')=G(u,q')$ 对任意 $p,q'\ge0$ 成立，见[带场逐行界](../../plateau/row.md#有限图)。

现在取 $a=t^2>0$，换到两源相等的点 $p=q=tf$。由 $Z(cp,q/c)=Z(p,q)$ 以及两组交换对称，此处
$$
      L_{p_u}=t\,m(a),\qquad
      J=-L_{q_u q_u}=-L_{p_u p_u}=t^2 B(a).
$$
这是沿第一实轴加场的正概率测度。在这份测度下 $C_*$ 为 $z_u$ 的复方差 $\langle|z_u-\langle z_u\rangle|^2\rangle$，故 $C_*\ge |L_{p_u p_u}|=J$。代入 (3)，另一端用 (4)，得到
$$
          \frac{sJ}{1+s\sqrt J}
                \le sG(u,u)+ t^3\delta\sqrt{B(0)} .                 \tag{5}
$$
若 $B(0)=0$，则 (1) 已成立。若 $B(0)>0$，则 $J>0$。取 $s=J^{-1/2}$，由 (4) 得
$$
       J/2\le G(u,u)+a\delta e^{3a\delta}J .
$$
取 $a\delta=1/10$，则 $J\le G(u,u)/(1/2-e^{3/10}/10)$，再用 (4) 及 $J=a B(a)$。由这组常数得 $B(0)\le 51\,G(u,u)\delta$。若 $\delta=0$，可令 $a\to\infty$，结论也成立。

## 窗的加法和两尺度比较

取[两对变量的正性](../../summable/average.md#两对变量的正性)中的 $S$，实色一律带 $\sqrt2$，则
$$
    S(u,u;f,f)=B_f(u),\qquad S(f,f;f,f)=D(f).
$$
$S$ 在两对之间对称，固定一对非负窗后对另一对半正定。于是对任意有限个非负窗 $f_j$，令 $h=\sum_j f_j$，有
$$
 \boxed{\quad
     \sum_j D(f_j)\le D(h)
              \le 51\,G(h,h)\left(\sum_j D(f_j)^{1/4}\right)^2 .
        \quad}                                                      \tag{6}
$$
下界先按第二对展开，只留两腿索引相同的项，换对后再只留对应的同指标项。被舍项分别有形如 $S(h,h;f_i,f_j)$ 或 $S(f_i,f_i;f_j,f_k)$ 的非负符号。上界对 $S(h,h;\cdot,\cdot)$ 用三角不等式，再对每个 $S(h,h;f_j,f_j)$ 用 (1)。特别是上界只花一次平方根，无须依次合并窗口。以上有限窗结论可直接送热力学极限。

在[题中端点及选态](../energy/README.md#模型和极限)下，本节 $g_R$ 表测试窗 $g$ 的采样。令
$$
      d_R(f)=\frac{D(f_R)}{G(f_R,f_R)^2},
              \qquad f_R(i)=f(i/R).
$$
固定两个非负、非零、光滑紧支体窗 $f,g$，也允许用固定正边长立方盒的指示函数。对充分大 $r$ 有
$$
 \boxed{\quad
      c\,(r/R)^3(X_r/X_R)^2 d_r(f)
               \le d_R(g)
               \le C\,(R/r)^3(X_r/X_R)\sqrt{d_r(f)}
        \qquad (R\ge C_0 r).
      \quad}                                                        \tag{7}
$$
常数可依赖窗和模型。右式对所有 $R\ge r$ 有效。确实由[盒和倍增及方差单位](../../../continuity/endpoint.md#方差单位和场)，$G(f_r,f_r)\asymp r^3 X_r$，$g_R$ 同理。把 $g_R$ 的支撑用 $O((R/r)^3)$ 个 $f_r$ 有正底的小盒的格点平移覆盖，则常数倍的对应平移窗之和 $h$ 支配 $g_R$。可使重叠有界，故 $G(h,h)\lesssim R^3X_R$。用 $D$ 的单调性、平移不变性及 (6) 得右式。对左式，当 $R/r$ 足够大时在 $g_R$ 有正底的盒内放进至少 $c(R/r)^3$ 个支撑不交的 $f_r$ 平移，使用 (6) 左侧。

对 $R/r$ 有界而 $f_r$ 过大无法装入时，刚才的放置只适用于缩小后的窗。此时对换 $g_R,f_r$ 用覆盖，给出 $c\,d_r(f)^2\le d_R(g)$。若是同一个中心在原点的盒窗，则 (7) 对所有 $R\ge r$ 成立。

## 一个预先固定的体窗即可

固定任意上述 $f$ 及任意趋于无穷的半径列。该列的所有标度子列极限都四点 Wick，当且仅当 $d_R(f)\to0$。充分性由 (7) 右侧取 $r=R$，得任一固定盒在该列亏损趋零。用[两对变量的界 (1)](../../summable/average.md#两对变量的正性)控制盒内全部带号测试，再由[端点矩界](../../../continuity/endpoint.md#方差单位和场)作 Schwartz 逼近。必要性对光滑窗直接用矩收敛和方差正底，对盒窗用支配它的光滑窗及 $D$ 的单调性。特别是只要有一条子列的欧氏截断四点不为零，那么在这条共同收敛子列上，**每一个**固定非负非零光滑紧支体窗的单实色四阶累积量都严格为负。由[场论传递](../README.md#必须再证什么)这正是所需非零截断 Wightman 四点的一个等价检验。

在[可积二荷纪录](fast.md#结果)的几何中取 $r=R$，令 $g$ 为该文的大窗。则该文的标准化大窗亏损至多为 $C\sqrt{d_R(f)}$，$f$ 可取真实端窗，也可另取任一固定正体窗。因此 (2)、(10) 两个信息结论中的大窗亏损均可换成 $d_R(f)$，幂指数和对数系数适当减小。若要事件本身也只用 $d_R(f)$ 定分辨率，把该文从 (8) 开始的上界参数取作 $C\sqrt{d_R(f)}$ 即可。这里没有证明这些亏损中任一个在临界尺度有正底。
