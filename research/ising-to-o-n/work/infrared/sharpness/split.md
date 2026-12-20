# 两份剩余图上的开迹传输

沿用[开迹预测](../orientation.md)的有限图、$H=L+R$、$\gamma=L^{\mathsf T} K R$。将 $d$ 个实坐标分成 $d_A,d_B\ge2$ 两组，令
$$
            T=c_A T_A+c_B T_B,\qquad c_A,c_B>0,\qquad c_A^2+c_B^2=1,
$$
两组各取一条单位轴。下文两个预测都来自只会逐次删边的同一种单组递推。两组维数与场系数相同时，交换两份剩余图就是时间反演。在共同状态上存在可逆电网，但传输所用的是有向移动。

## 权与转移

对每组 $\alpha=A,B$，取其维数的单位球面模型、同一普通边耦合 $J_{ij}$，场 $c_\alpha H$。用 $Z_\alpha(a),w_i^\alpha(a)$ 表示重数 $a$ 的配分及插入本组 $T_{\alpha,i}$ 的权，含重数阶乘和全部耦合，**不除以配分**。把插入点与哪一侧的场腿配对迹相连分开记为 $w_i^{\alpha,L}$ 和 $w_i^{\alpha,R}$。以 $a_i$ 表示 $a$ 在 $i$ 的总度，含场边。取
$$
 C_i^\alpha(a)=a_i+d_\alpha-1,\qquad
 F_m(n)=2^{n/2}\frac{\Gamma((m+n)/2)}{\Gamma(m/2)} .
$$
故 $F_m(n+2)=(m+n)F_m(n)$。按[单组递推](../orientation.md#局部递推)有
$$
 C_i^\alpha(a)w_i^\alpha(a)
 =c_\alpha H_i Z_\alpha(a-e_{i,\mathrm{field}})
                +\sum_j J_{ij}w_j^\alpha(a-e_{ij}) .                  \tag{1}
$$

用 $Z$ 表示原 $d$ 维模型的配分。状态 $x=(i,a,b)$ 表示到达 $i$ 时，第一份图已收到 $a$，第二份还余 $b$。状态质量定义为
$$
 M(x)=\frac{w_i^A(a)w_i^B(b)}{c_A c_B Z}
   \prod_\ell
   \frac{F_{d_A}(a_\ell+\delta_{i\ell})F_{d_B}(b_\ell+\delta_{i\ell})}
        {F_d(a_\ell+b_\ell)} .                                       \tag{2}
$$
零质量状态略去。往 $y=(j,a+e_{ij},b-e_{ij})$ 的移动质量为
$$
 \boxed{\quad
 P_{xy}= M(x)\frac{J_{ij}w_j^B(b-e_{ij})}{C_i^B(b) w_i^B(b)}
       = M(y)\frac{J_{ij}w_i^A(a)}{C_j^A(a+e_{ij}) w_j^A(a+e_{ij})}.
 \quad}                                                              \tag{3}
$$
第二个等号只用 $F_m(n+2)/F_m(n)=m+n$，在 $i,j$ 各消去一个分母。由 (1) 在 $x$ 补上开始、停止质量
$$
 I(x)= M(x)\frac{c_A H_i Z_A(a-e_{i,\mathrm{field}})}
                         {C_i^A(a)w_i^A(a)},\qquad
 O(x)= M(x)\frac{c_B H_i Z_B(b-e_{i,\mathrm{field}})}
                         {C_i^B(b)w_i^B(b)}
$$
后，入量与出量各为 $M(x)$。由 $|b|$ 每次减一，故从 $I$ 出发按 $P/M$ 并以 $O/M$ 停止构成有限路径测度，状态访问量恰为 $M$。也可以固定两份图的普通边总重数和各自场边数作此论证，此时只有有限个状态。

## 还原物理权

把原自旋两组半径写为 $r_\ell,s_\ell$，$r_\ell^2+s_\ell^2=1$。在先验下 $r_\ell^2$ 独立且为 $\operatorname{Beta}(d_A/2,d_B/2)$，故
$$
               \mathbb E_0 r_\ell^x s_\ell^y
                  =\frac{F_{d_A}(x)F_{d_B}(y)}{F_d(x+y)} .
$$
由此，(2) 的乘积等于
$(d+a_i+b_i)\mathbb E_0[r_i s_i\prod_\ell r_\ell^{a_\ell}s_\ell^{b_\ell}]$。在 (3) 的第一项消去 $C_i^B$ 后，乘积恰成为
$\mathbb E_0[r_i s_j\prod_\ell r_\ell^{a_\ell}s_\ell^{(b-e_{ij})_\ell}]$。因此
$$
 \sum_{x\to y:\ i\to j}P_{xy}
     =\frac{J_{ij}}{c_A c_B}\langle T_{A,i}T_{B,j}\rangle
     =J_{ij}\langle T_iT_j-Y_iY_j\rangle .                            \tag{4}
$$
这里 $T_{A,i}$ 是原自旋的真实坐标，$Y$ 是任意与 $T$ 正交的单位轴。最后一步把 $T_A,T_B$ 在 $T$ 及其正交方向分解。由 (1) 开始质量的同一计算给
$$
          \sum_{a,b} I(i,a,b)=H_i\langle T_{B,i}\rangle/c_B
                             =H_i\langle T_i\rangle .
$$
特别地所有总质量有限。

令 $\xi,\eta$ 为起止点在左侧的指示，置
$$
     A_x=w_i^{A,L}(a)/w_i^A(a),\qquad B_x=w_i^{B,L}(b)/w_i^B(b).
$$
由 (1) 的两侧分解，给定到达状态 $x$ 时，两者独立，均值各为 $A_x,B_x$。给定移动 $x\to y$ 时，相应均值为 $A_x,B_y$。将 $I$ 乘 $B_x$ 再求和，上一式左侧相应的右端变成 $H_i(KL)_i$。确实，第二组中把从 $i$ 出发、与左场腿相连的那条迹改成该组一个正交于 $T_B$ 的横色，场端系数 $c_B$ 被消掉，半径权不变。故
$$
             \int \xi(1-\eta)=\int (1-\xi)\eta=\gamma .
$$
因此[两次鞅平方变差](../orientation.md#历史状态上的质量)与剩余项公式全部适用，两个预测现在完全对称。

## 交换反演和有向偏差

进一步取 $d_A=d_B$、$c_A=c_B$。令 $\tau(i,a,b)=(i,b,a)$，则
$$
 M(\tau x)=M(x),\quad I(\tau x)=O(x),\quad
 P_{\tau y,\tau x}=P_{xy},\quad A_{\tau x}=B_x .
$$
向前与向后的核各以一半概率混合，开始及停止当作吸收，就得到以 $M$ 为参考的可逆核。可是原迹每次都向前，$P_{yx}$ 一般为零。

令 $f_x=f_i$，$f$ 在 $L$ 上为一、在 $R$ 上为零。设
$$
 t_x=\tfrac12(A_x+B_x),\qquad z_x=\tfrac12(A_x-B_x).
$$
则
$$
  2\gamma=\sum_{x\to y}P_{xy}(f_x-f_y)
                        \big[(t_x-t_y)+(z_x+z_y)\big].                \tag{5}
$$
第一项由鞅等距及 Cauchy 至多为 $\sqrt{2\gamma{\cal C}(f)}$，其中
$\mathcal C(f)=\sum P_{xy}(f_x-f_y)^2$ 由 (4) 给出。第二项在交换反演下保持原值。它也恰等于
$$
 \sum_x M(x)z_x
       \left(\sum_y \frac{P_{xy}}{M(x)}(f_x-f_y)
             -\sum_y \frac{P_{yx}}{M(x)}(f_x-f_y)\right).
$$
所以即使有精确交换反演，也还需控制奇预测与两种移动方向偏差的乘积。仅用可逆核的 Dirichlet 型会遗漏这一项。

## 带一阶磁化权的奇预测

令 $B$ 含全部 $f$ 的变化边及其端点，$l_i>0$ 是 $B$ 上任意权。记
$$
 D_B(l)=\sum_{x=(i,a,b),\,i\in B} M(x)\,l_i(A_x-B_x)^2 ,
 \qquad
 E_f(l)=\sum_{x\to y:\ f_x\ne f_y}
           P_{xy}(f_x-f_y)^2(1/l_i+1/l_j).
$$
由 $z_x=(A_x-B_x)/2$，
$$
 (z_x+z_y)^2\le(1/l_i+1/l_j)(l_i z_x^2+l_j z_y^2).
$$
每个状态的移动入量和出量都至多为 $M$，所以
$$
 \boxed{\qquad 2\gamma\le
    \sqrt{2\gamma \mathcal C(f)}+\sqrt{D_B(l) E_f(l)/2} .\qquad}      \tag{6}
$$
若取 $l_i=\langle T_i\rangle$，用 (4) 和
$\langle T_iT_j-Y_iY_j\rangle\le l_i l_j$，得
$$
                E_f(l)\le
         2\sum_{\{i,j\}}J_{ij}(f_i-f_j)^2(l_i+l_j)                    \tag{7}
$$
右侧只计变化边。遇有零磁化点，可先给权加正数再取极限，这些点邻接的实际移动质量由同一上界为零。

### 回到原模型

在[自由柱](../hodge.md)上取 $N\ge5$。这里把两个端场的方向都定为 $cX+bT$，$c,b>0$，$c^2+b^2=1$，中段场只沿 $X$。以 $L^{\rm orig},R^{\rm orig}$ 表示原图两组端场的标量强度，$J_{ij}^{\rm orig}$ 表示原耦合，$K^{\rm orig}$ 表示任意未受场轴的二点函数。写
$$
      z_i^{\rm orig}=(K^{\rm orig}(L^{\rm orig}+R^{\rm orig}))_i,
      \qquad l_i^{\rm orig}=\langle T_i\rangle_{\rm orig}
                            =b z_i^{\rm orig}.
$$
这个 $z_i^{\rm orig}$ 与 (5) 中的奇预测 $z_x$ 不同。

固定包含 $T$ 且正交于 $X$ 的四维子空间，条件于所有自旋在其正交补的投影。若所余半径为 $\lambda_i$，四维归一化模型的参数为
$$
 J_{ij}=\lambda_i\lambda_j J_{ij}^{\rm orig},\qquad
 L_i=b\lambda_i L_i^{\rm orig},\qquad R_i=b\lambda_i R_i^{\rm orig}.
$$
在四维内取 $d_A=d_B=2$，$c_A=c_B=1/\sqrt2$，即每组受场强度为 $b\lambda_i(L_i^{\rm orig}+R_i^{\rm orig})/\sqrt2$。记上横线为对正交补数据的平均。精确有
$$
   \bar\gamma=b^2(L^{\rm orig})^{\mathsf T} K^{\rm orig}R^{\rm orig}.
$$

这里可以有两种选权。第一种用每个条件模型的归一化磁化 $l_i=\langle T_i\rangle$，(7) 取平均时用
$\overline{\lambda_i\lambda_j l_i}\le \overline{\lambda_i l_i}=l_i^{\rm orig}$。
第二种直接取确定性权 $l_i=l_i^{\rm orig}$。此时先平均 (4)，再用[原模型的协方差支配](quaternion.md#四维子空间)得
$$
 \overline{\sum_{x\to y:\ i\to j}P_{xy}}
    = J_{ij}^{\rm orig}\langle T_iT_j-Y_iY_j\rangle_{\rm orig}
    \le J_{ij}^{\rm orig} l_i^{\rm orig} l_j^{\rm orig} .
$$
于是两种选权都满足
$$
   \overline{E_f(l)}\le
    2\sum_{\{i,j\}} J_{ij}^{\rm orig}(f_i-f_j)^2
                             (l_i^{\rm orig}+l_j^{\rm orig}).
$$
更一般地，第一种也可取 $\lambda_i\langle T_i\rangle$，因为 (7) 前的乘积上界里仍有 $\lambda_i\lambda_j$。这些权都在零和一之间。

取中段线性过渡，单步至多 $C/n$。沿[异常必要样本](../orientation.md#自由柱上的后果)，有
$$
 \sum_{i\in B} l_i^{\rm orig}=o(n^2\bar\gamma),\qquad
             \overline{\mathcal C(f)}+\overline{E_f(l)}
                          =o(\bar\gamma).
$$
平均 (6) 后再用 Cauchy 得
$$
       \boxed{\qquad \overline{D_B(l)}\,/\,\bar\gamma
                              \longrightarrow\infty .\qquad}         \tag{8}
$$
因此只须把访问质量中两个预测的平方差再乘一阶磁化后控制在 $O(\bar\gamma)$。与无权检验相比，低磁化区的要求相应放宽。这个有权界还未得到。

## 只保留两组半径的边预测

在 (4) 的推导中，将带有 $w_i^{A,L}$、$w_j^{B,L}$ 的边权分别还原，而不保留重数。给定全部 $r,s$ 后，两组是独立的球面铁磁模型。令
$$
   m_i^A=\mathbb E[T_{A,i}\mid r,s],\qquad
   m_i^B=\mathbb E[T_{B,i}\mid r,s]
$$
为包含半径的真实条件均值。在第一组取横向真坐标 $Y_A$，记
$$
  h_i^A=\frac{c_A\sum_k L_k\mathbb E[Y_{A,i}Y_{A,k}\mid r,s]}{m_i^A},
$$
第二组同理。分母为零时任取零。按组内的整体转动，$0\le h_i^\alpha\le1$。由半径积分，边权下的 $A_x,B_y$ 条件均值恰为 $h_i^A,h_j^B$。因此有不含剩余重数的恒等式
$$
  2\gamma=\sum_{ij}\frac{J_{ij}}{c_Ac_B}(f_i-f_j)
                  \mathbb E\big[m_i^A m_j^B(h_i^A-h_j^B)\big],        \tag{9}
$$
边计两个方向，期望对原 Gibbs 律的半径边缘取。也可分别在两组内把通向左端的标记迹换为本组横色来验证。

以 $\Lambda_{ij}=\max(m_i^A,m_j^B)$，令
$$
 D_{\rm rad}=\sum_{ij:\ f_i\ne f_j}\frac{J_{ij}}{c_A c_B}
     \mathbb E\left[m_i^A m_j^B\Lambda_{ij}(h_i^A-h_j^B)^2\right].
$$
按这一天然的局部权作 Cauchy，
$$
 (2\gamma)^2\le D_{\rm rad}
       \sum_{ij:\ f_i\ne f_j}\frac{J_{ij}}{c_A c_B}(f_i-f_j)^2
                           \mathbb E\min(m_i^A,m_j^B).                \tag{10}
$$
在四维条件模型中，平均第二因子时记住 $J_{ij}=\lambda_i\lambda_j J_{ij}^{\rm orig}$。由
$\overline{\lambda_i\mathbb E m_i^A}=c_A l_i^{\rm orig}$
及其第二组版本，它至多为 $C n^{-2}\sum_{i\in B} l_i^{\rm orig}$。因而在同一异常列上还要求
$$
                    \overline{D_{\rm rad}}/\bar\gamma\to\infty .
$$
这个检验只涉及两组半径互补的二维模型在相邻点上的左端响应比例。与 (8) 中的同点判据相比，它直接读出边两端的连续条件均值，但包含两组内部沿边变化造成的差。
