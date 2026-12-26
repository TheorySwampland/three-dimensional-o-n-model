# 只在极限核上检验平方幂的平面断开比较

**条件定理，研究推导待复核。** 三维最近邻 XY 取 $\beta_\chi$ 零场自由态的磁高斯列。假定
$$
    \frac{X_s}{X_R}\le C\left(\frac{s}{R}\right)^p\quad(1\le s\le R),\qquad
           c(x)\lesssim |x|^{-\lambda}\quad(0<|x|\le1),
              \qquad p>0,\quad 1<\lambda<3/2 .
                                                                    \tag{1}
$$
$c$ 是定标后单色核的极限。则[平面预测](plane.md)及[平行带预测](strip.md)仍成立。即对一张坐标面或两张平行坐标面组成的切口 $\Pi_R$，中间带或一侧上的非负测试 $f$，切去部分上的任意有号测试 $b$，在该两文的单位下仍有
$$
        G_{-\Pi_R}(f_R,f_R)
                      \le G(f_R-b_R,f_R-b_R)+o(R^3 X_R).
$$
这里 $b$ 在单面时支于另一侧，两面时支于两外侧。实际二点平方积分可沿原格列无界。

使用[分离标签](pair.md)的 $\mathscr B,\Lambda=M+N,\beta,U,\eta$。关键是该文 (7) 左边的 $\eta$ 只按高斯配对计算，$N$ 按空间位置是正测度，但没有得到半正定性。因此还需把表示局部平方的读数换成真随机变量。

## 小胞尺度和单圈大矩

在 $D$ 取边长 $r$ 的二进胞 $Q$，令
$$
         M_r=r^{-3}\iint_{Q^2}c(x-y)\,dx\,dy,\qquad a(r)=M_r/r^3 .
$$
取 $\lambda<\lambda'<3/2$，在每段二进尾上取 $r^{\lambda'}a(r)$ 最大处。由[质量表示](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)、[小胞条件](match.md)的证明及 (1)，沿这一串 $r\downarrow0$ 有
$$
 \begin{aligned}
       &a(r)\gtrsim r^{-1},\qquad a(r)\lesssim r^{-\lambda},\\
       &c(v)\lesssim a(r)
          \begin{cases}
             (r/|v|)^{\lambda'},&0<|v|\le r,\\
              r/|v|,&r\le |v|\le\operatorname{diam}(D).
          \end{cases}
 \end{aligned}                                                      \tag{2}
$$
第二行后段用 $s c(se_1)$ 不增。特别 $\iint_{Q^2} c^2\lesssim M_r^2$。

对极限中的宏观圈及任意 $\epsilon>0$、$k<\infty$，
$$
                \left\|\sup_{i,Q} A_i(Q)/M_r\right\|_{L^k}
                                        \lesssim_{k,\epsilon} r^{-\epsilon}.
                                                                    \tag{3}
$$
事实上对充分大的偶数 $m$，有 $E\sum_i A_i(Q)^m\le C_m M_r^m$。在该胞内重复[分离标记 (4)](pair.md#只在非对角取极限)的分格。对边长 $s\le r$ 的任一子胞，互距至少 $s/L$ 的 $m$ 次占据由交替定向及 (2) 最多付
$$
            C_{m,L} M_r^m(s/r)^{(3-\lambda')m}.
$$
这是分离后才取的极限，故可直接用 $c$ 控制，镜像边也不超过同一上盖。分离失败时仍把 $(Cm)^m$ 倍费用递交给子胞。取 $m$ 足够大再取 $L$，使 $(Cm)^m L^{3-\min(p,3-\lambda')m}<1/2$，则末端的任意深剩余由 (4) 的原幂 $p$ 消去。由几何求和得单胞结论。对 $O(r^{-3})$ 个胞求和并取 $m$ 任意大即得 (3)。

## 形式协方差只保留迹

取任意连续非负紧支 $w$，每胞取一测试值 $w_Q$。记
$$
       d_Q=\sqrt{w_Q/M_r},\quad
       v_i=(d_Q A_i(Q))_Q,\quad
       x=\sum_i\xi_i v_i,\quad P=\sum_i v_i v_i^{\mathsf T},
       \quad B_{Q Q'}=d_Q d_{Q'}N(Q,Q').
$$
于是 $e=(d_Q\eta(Q))_Q$ 的形式协方差阵是 $B$。由[剩余正测度的矩 (5)](pair.md#微小圈的剩余正测度)及 (2)，对任意有限 $k\ge2$，
$$
 \begin{aligned}
       \big\|\|B\|_{\rm HS}\big\|_{L^k}
          &\lesssim_k M_r^{-1}
             \left[\sum_{Q,Q'}\!
             \left(\int_{Q\times Q'}(1+c(y-z)^2)\,dy\,dz\right)^2\right]^{1/2}\\
          &\lesssim_k M_r r^{-3/2}\lesssim_k r^{3/2-\lambda}.
 \end{aligned}                                                      \tag{4}
$$
每胞一行中的括号内积分，在第 $j$ 个胞距层至多为 $C M_r^2/(1+j)^2$，每层有 $O((1+j)^2)$ 个胞。

以 $b_r=E\sum_Q d_Q^2 V(Q)^2$ 取确定中心，期望在两份真正独立的高斯场上。置
$$
           Y_r=|x|^2+\operatorname{tr} B-b_r,\qquad
           H_r=\sum_Q d_Q^2 V(Q)^2-b_r .
$$
$Y_r$ 是**实际**随机变量，只将形式协方差的迹加回来。由[自乘胞公式 (5)](match.md#三张等律的表)，$H_r$ 在二阶下收敛到
$$
             S(w)=({:X^2:}+{:Y^2:}+{:X'^2:}+{:Y'^2:})(w).
$$
连续权可用胞值，因一次收缩的边缘密度一致有界，四阶误差只用上确界。固定混沌给全部固定次矩收敛。

以下证明对所有固定 $n\ge0$，
$$
                         E\beta Y_r^n\longrightarrow
                                    \mathscr B\big(S(w)^n\big).      \tag{5}
$$
还可令 $\beta=1$，此时右边也用相应的无限制泛函。各固定 $r$ 有所有所需矩，由[分离标记 (6)](pair.md#微小圈的剩余正测度)即得。

为处理 $P$，由二次符号和的方差公式，
$$
 \|P\|_{\rm HS}^2
   =\sum_i|v_i|^4+\tfrac12\operatorname{Var}_\xi |x|^2,\qquad
 \sum_i|v_i|^4\le \|w\|_\infty^2
         \left(\sup_{i,Q}\frac{A_i(Q)}{M_r}\right)^2\sum_i A_i(D)^2 .
$$
后一和至多 $\Lambda(D,D)$。于是对每个 $n\ge2$ 及每个 $\epsilon>0$，
$$
                  \big\|\|P\|_{\rm HS}\big\|_{L^n}
                              \lesssim_{n,\epsilon}
                                 r^{-\epsilon}+\|Y_r\|_{L^n}.        \tag{6}
$$
这里方差只按符号计算，故可把 $|x|^2$ 换成 $Y_r$ 后再放大到二阶矩。

## 逐个固定阶吸收误差

按[分离矩的全部内容 (7)](pair.md#分离矩的全部内容)，
$$
            \mathscr B(H_r^n)=E\beta\, E_*(|x+e|^2-b_r)^n .
$$
给定 $x,B$ 后，形式上的对数母函数满足
$$
 \log E_*\exp\{z(|x+e|^2-b_r)\}
      =zY_r+\sum_{l\ge2}2^{l-1}z^l
                          \left(\frac{\operatorname{tr}B^l}{l}
                                           +x^{\mathsf T}B^{l-1}x\right).
                                                                    \tag{7}
$$
这只涉及多项式恒等式，可在 $B$ 正定时用配方证明，再逐阶延拓至任意对称阵。给定无色资料，二次符号和有
$$
     \|x^{\mathsf T} B^{l-1}x\|_{L^n(\xi)}
                   \le C_n \|P\|_{\rm HS}\|B\|_{\rm HS}^{l-1}.
$$
确实其均值为 $\operatorname{tr}(PB^{l-1})$，去均值后的二阶矩至多 $2\operatorname{tr}(P B^{l-1}P B^{l-1})$。二次公平符号的固定次矩由二阶矩控制，亦可直接将系数取模后按高斯配对放大。有限圈截断后可由平方可和性放开。

固定偶数 $n\ge2$，在 (7) 取指数再取 $z^n$ 系数。除 $Y_r^n/n!$ 外，每项含至少一个 $l\ge2$ 的括号。若用了 $h$ 枚 $Y_r$ 和 $j$ 个二次符号和，则 $h+2j\le n$ 且 $h+j\le n-1$。先对符号用 Hölder，再对无色资料用 Hölder，$Y_r$ 与 $\|P\|_{\rm HS}$ 的每个因子只须用到 $n$ 次矩，仍有余量留给 $\|B\|_{\rm HS}$ 任意固定次矩。每个二次符号和至少带一枚 $\|B\|_{\rm HS}$，每个高阶迹至少带两枚。由 (4)、(6) 取 $\epsilon<(3/2-\lambda)/2$，得
$$
 \left|\mathscr B(H_r^n)-E\beta Y_r^n\right|
                 \le C_n r^{(3/2-\lambda)/2}
                                       (1+\|Y_r\|_{L^n}^{\,n-1}).
$$
先令 $\beta=1$，由左边第一项有界，得 $\sup_r\|Y_r\|_{L^n}<\infty$。再用一般 $\beta$ 得 (5)。奇数次同理，用高一个偶次的界即可。无限制泛函与带 $b_R$ 的泛函总能在同一抽取上处理。

## 传到半图

对任意实多项式 $P$，(5) 给出
$$
                       \mathscr B\big(P(S(w))^2\big)\ge0 .
$$
$S(w)$ 在通常的高斯概率下有小的双向指数矩，故如[非负函数的移入](trace.md#非负函数的移入)，此结论推广到任意非负、平方可积的 $S(w)$ 可测函数。$\mathscr B$ 的范数与 $b_R$ 无关。于是对 $0\le s\le t$ 及 $M\ge1$，可使用
$$
    \mathscr B\!\left(e^{-sS(w)/2}-M^{-1}e^{-tS(w)/2}\right)
              \ge -\frac{C_D}{M}
                    \left\|e^{-tS(w)/2}\mathbf1_{\{e^{-tS(w)/2}>M\}}\right\|_2 .
$$
这里用到的是极限空间的正部和负部。左边按 (2) 就是相应两份半图向量平方的加权差的极限。让 $b_R$ 挑选该差为负的指标，沿实现上极限的子列做上述抽取，得到[半图向量的穿零代价 (4)](plane.md#正平方的半图向量)。由该文的时间网格，负部平方和趋零。随后的单面比较及[平行带中的有限近似](strip.md#只在一侧先作有限近似)只用普通磁窗矩即可。

因此实际二点平方和的发散在 (1) 下不再阻碍上述两种断开比较。这里仍保留极限核的小尺度幂上界，未处理其平方也不局部可积的情形。
