# 两张相邻实层的平移与同一个光滑测试

[四分之一次幂的平滑](temper.md)在实际两层上给出小梯度，但参考柱长度随位置改变。本页改用半柱两侧在**同一个实层位置**的端向量，再取正负两个小幂。得到的同一函数在单根柱中的相邻两个位置上都有梯度界，还保持一格平移的平均落差。所有比较均在一根原柱的同一侧。

## 一　两条边和四个端函数

取 $2\le i<L$。记 $U=X_{i-1},X=X_i,Y=X_{i+1}$，$p=p_i$。$\Gamma_-,\Gamma_+$ 分别为 $(U,X),(X,Y)$ 的真实联合律，$s_-=s_i,\ s_+=s_{i+1}$ 为其配平差。按[高斯中点](temper.md#二原柱上的一个光滑函数)取 $T=A A^*$，两个位置都按核
$$
           K_{x,y}=\mathcal N(\sqrt\beta(x+y),I)
$$
补入 $H_-,H_+$，边缘为 $\rho_-,\rho_+$。记
$$
     l=A^*d_i,\quad l_-=A^*d_{i-1},\quad
     u=A^*a_i,\quad u_+=A^*a_{i+1},\quad
                     F=\log(u/l).
$$
于是 $\rho_-,\rho_+$ 相对标准高斯的密度分别为 $l_- u,l u_+$。仍用[同向移窗](shift.md)的 $B_i=\log(a_i/a_{i-1}),\ M_i=p_i B_i$。用[布朗读数](harmonic.md)的两种位移增量
$$
   b_i=p_i\log(d_i/d_{i+1}),\qquad
   m_+=M_{i+1}-M_i,\qquad m_-=b_{i-1}-b_i .
$$
两者非负，$b_i\le V_0,\ M_i\le V_i$。

定义
$$
  c_+=2C_A(p,\rho_+),\qquad c_-=2C_A(p,\rho_-),\qquad
  h_+=c_+-b_i,\qquad h_-=c_--M_i,\qquad h_i=h_++h_- .
$$
由[交替变分](alternate.md#一半步的代价)，有
$$
    0\le c_\pm-V_i\le2s_\pm,\qquad
         h_+\ge V_i-V_0\ge H_i,\qquad h_-\ge0 .                      \tag{1}
$$
本页 $H_i=R_i-V_0$，其中 $R_i=p_i v_i$。

## 二　两种方向的条件指数损失

置
$$
   J_e(t;V)=
        \mathbb E_{\Gamma_e}\big[\log K_{x,y}e^{tV}
                                      -t K_{x,y}V\big],\quad e=-,+ .
$$
记 $\zeta_+$ 为给定 $X$ 后，用相同半核 $A(X,h)$，但将另一臂 $u_+$ 换成 $u$ 并归一所得的中点律。$\zeta_-$ 相应将 $l_-$ 换成 $l$。具体地，
$$
     \zeta_+^x(dh)=\frac{A(x,h)u(h)}{a_{i-1}(x)}d\tau(h),\qquad
     \zeta_-^x(dh)=\frac{A(x,h)l(h)}{d_{i+1}(x)}d\tau(h).
$$
令 $d_\pm$ 为 $(X,H_\pm)$ 的实际律相对于 $p(dx)\zeta_\pm^x(dh)$ 的相对熵。则
$$
 \boxed{\begin{aligned}
     0&\le d_\pm\le m_\pm ,\\
   \rho_+F&=2iR_i+c_+-M_i-d_+,\qquad
   \rho_-F=2iR_i-c_-+b_i+d_- ,\\
   J_+(-1;F)&\le h_++m_+-d_+,\qquad
   J_-(1;F)\le h_-+m_--d_-,\\
   J_+(1/3;F)&\le\tfrac23s_++\tfrac13 d_+,\\
   J_-(-1/3;F)&\le\tfrac23s_-+\tfrac13 d_-.
 \end{aligned}}                                                      \tag{2}
$$

**证明。** 把 $X$ 的真实边缘保持不动。向外走的另一端 $Y$ 从条件核 $T(x,y)a_{i+1}(y)/a_i(x)$ 换成 $T(x,y)a_i(y)/a_{i-1}(x)$，实际联合律相对于改后律的相对熵就是 $m_+$。向内对 $U$ 将条件核 $T(x,y)d_{i-1}(y)/d_i(x)$ 换成 $T(x,y)d_i(y)/d_{i+1}(x)$，相对熵是 $m_-$。补入相同的高斯核后投影到 $(X,H_\pm)$，给 (2) 第一行。具体有
$$
    d_+=\rho_+\log(u_+/u)-M_i,\qquad
    d_-=\rho_-\log(l_-/l)-b_i .
$$
另由半步代价直接展开，
$$
      c_+=-2iR_i+\rho_+\log(u_+/l),\qquad
      c_-= 2iR_i+\rho_-\log(l_-/u).
$$
两对式子相减即得第二行。

对第三行，在给定 $X$ 后用更换另一端条件核的熵不等式，得到
$$
 \begin{aligned}
  \Gamma_+\big(\log K_{x,y}e^{-F}\big)
      &\le m_++p\log\zeta_+^x(e^{-F})
       =m_++p\log(d_{i+1}/a_{i-1}),\\
  \Gamma_-\big(\log K_{x,y}e^{F}\big)
      &\le m_-+p\log\zeta_-^x(e^{F})
       =m_-+p\log(a_{i-1}/d_{i+1}).
 \end{aligned}
$$
第一式右侧中的 $p\log(d_{i+1}/a_{i-1})=-2iR_i+M_i-b_i$。与第二行合并即证。

最后在 $\Gamma_+$ 上写 $F=\log(u_+/l)-\log(u_+/u)$。第一项按[真实边上的条件指数矩](temper.md#一任意相邻边缘的条件指数矩)有 $J_+(1/2;\log(u_+/l))\le s_+$。第二项有
$$
                 J_+(-1;\log(u_+/u))\le d_+ .
$$
事实上原柱中 $\mathbb E[(u/u_+)(H_+)\mid X]=a_{i-1}(X)/a_i(X)$，故对 $\log K_{x,y}(u/u_+)$ 先给定 $X$ 再用 Jensen，平均至多是 $-M_i$。用指数 $3/2,3$ 的 Hölder 结合两项得到 (2) 第四行。在 $\Gamma_-$ 上写 $-F=\log(l/l_-)+\log(l_-/u)$，前一项用 $\mathbb E[(l/l_-)(H_-)\mid X]=d_{i+1}(X)/d_i(X)$，后一项用同一条件指数矩，得到最后一行。

## 三　同一函数在两个位置的均值与梯度

置 $t=1/6$，
$$
      G_i^+(x,y)=t^{-1}\log K_{x,y}e^{tF},\qquad
      G_i^-(x,y)=-t^{-1}\log K_{x,y}e^{-tF},\qquad
                   G_i=G_i^++G_i^-.
$$
这些是对两端交换对称、关于共同内部旋转不变的光滑函数，均只读 $x+y$。有
$$
 \boxed{\begin{aligned}
    (\Gamma_+-\Gamma_-) G_i^+&\ge h_+-d_+-m_-,\\
    (\Gamma_+-\Gamma_-) G_i^-&\ge h_--d_--m_+,\\
    (\Gamma_+-\Gamma_-) G_i&\ge h_i-2(m_++m_-),\\
    (\Gamma_++\Gamma_-)|\nabla G_i|^2
       &\le C\beta(h_i+s_i+s_{i+1}+m_++m_-).
 \end{aligned}}                                                      \tag{3}
$$
最后一行允许取环境梯度，平方项包括两个端点。

确实由 Jensen 和 $J_e$ 关于参数的凸性，
$$
     0\le\Gamma_e G_i^+-\rho_e F\le J_e(1;F),\qquad
     0\le\rho_e F-\Gamma_e G_i^-\le J_e(-1;F).
$$
在第一行下界中只扣去 $J_-(1;F)$，在第二行只扣去 $J_+(-1;F)$，用 (2) 即证。梯度如[小幂平滑 (3)](temper.md#二原柱上的一个光滑函数)，
$$
           \Gamma_e|\nabla G_i^\pm|^2
               \le (4\beta/t^2)J_e(\pm2t;F).
$$
四种组合全部由 (2) 控制，得到 (3)。尤其 $G_i^+$ 在 $\Gamma_+$ 下、$G_i^-$ 在 $\Gamma_-$ 下的梯度平方只需对应的 $s_\pm+m_\pm$。另两种组合在此处保留 $h_\pm$ 中的一项。

## 四　原柱连续一段和它的一格平移

对 $2\le a\le b<L$，在同一组变量 $x_a,\ldots,x_{b+1}$ 上取
$$
       G_{a:b}(x)=\sum_{i=a}^b G_i(x_i,x_{i+1}).
$$
记 $P_+$ 为原柱在第 $a,\ldots,b+1$ 层上的律，$P_-$ 为同一原柱在第 $a-1,\ldots,b$ 层上的律，后者按相对位置识别变量。$\lambda=(P_++P_-)/2$。当 $m_\pm$ 需随 $i$ 变化时在括号中标出。设
$$
       D=\sum_{i=a}^b h_i,\qquad
       M=\sum_{i=a}^b(m_+(i)+m_-(i)).
$$
则
$$
 \boxed{\begin{aligned}
    (P_+-P_-)G_{a:b}&\ge D-2M,\\
    \lambda(|\nabla G_{a:b}|^2)
          &\le C\beta (D+M+s_a+s_{b+1}),\\
          D&\ge \sum_{i=a}^b H_i+2\sum_{i=a+1}^b s_i .
 \end{aligned}}                                                      \tag{4}
$$
关键是每个内部的 $s_i$ 都在不同位置的两项中相加得到。具体地，由半步的代价相加，
$$
      [c_+(i-1)-V_{i-1}]+[c_-(i)-V_i]=2s_i .
$$
各项非负。又 $V_i-b_i\ge H_i,\ V_i-M_i\ge0$，故得第三行。对 (3) 求和，一张实层最多出现于两项，得到 (4) 前两行。

在固定中心异常的同阶自由柱上，取 $[a,b]\subset[c_0 L,L/3-1]$，$b-a\ge c_0 L$，其中 $c_0>0$ 固定。为免使用指定端点的单步代价上界，取
$$
    w_i=L^{-1}\min(i-a+1,b+1-i),\qquad
        G=\sum_{i=a}^b w_i G_i,\qquad D_w=\sum_{i=a}^b w_i h_i .
$$
由[频带下界](band.md#一结论)，$D_w\ge c L\log L$。由[一步位移增量](shift.md#一窗口相对熵的差分)和[另一侧增量](harmonic.md#二整个布朗观测轨道)，$M\le C\log^2(2L)$。此外[分段代价](action.md#结论)给 $\sum_{i\le L/2}s_i\le C L\log^2 L$。从而
$$
   (P_+-P_-)G\ge D_w-2M,\qquad
            \lambda(|\nabla G|^2)\le C\beta\big(D_w+M+L^{-1}\log^2(2L)\big).
$$
确实每个内部 $s_i$ 的两个系数平方和至多为 $C\min(w_{i-1},w_i)$，仍可被 $D_w$ 吸收；两端位置只付 $L^{-2}(s_a+s_{b+1})$。所以
$$
     \boxed{\quad
       \frac{\lambda(|\nabla G|^2)}{\operatorname{Var}_\lambda G}
                             \le C_\beta/D_w\le C'/(L\log L) .
     \quad}                                                         \tag{5}
$$
这一次只在同一柱同一正臂上平移一格。和[延长固定比例的检验](ramp.md)相比，这里的测试有更特别的形式，是一列只读相邻两层之和的光滑对称函数的加权和。每项允许随位置改变。式 (5) 没有得到相应混合律的谱隙下界。
