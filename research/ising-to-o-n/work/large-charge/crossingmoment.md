# 把界面测试移过观测层的三阶矩引理

设 $P$ 是概率空间上可逆平稳 Markov 核的算子，并且在 $L^2$ 上谱包含于 $[0,1]$。取实观测 $q$。令 $A(n)>0$，$n=1,2,\ldots$，给定 $0\le\gamma<2/3$，假设
$$
 A(m)\le C_0(n/m)^\gamma A(n)\qquad(1\le m\le n).                    \tag{1}
$$
对全部整数 $u\ge m\ge1$ 假设
$$
 \|q\|_3\le C_0 A(1),\qquad
 \|P^m(q P^u q)\|_2\le C_0 A(m)^2 .                                 \tag{2}
$$
第二式是分居四个不同层的四点矩的平方根，见[任意横向权 (5)](aspect.md)。如果需要可将它理解为对 $L^{3/2}$ 中乘积施加 $P^m$ 后的二范数。

**结论。** 有常数 $C$ 只依赖 $C_0,\gamma$，使
$$
 \boxed{\qquad \|P^R q\|_3\le C A(R)\qquad(R\ge1).\qquad}             \tag{3}
$$
特别地，结论对状态空间、有限图大小和时间尺度一致。这里 $P^m q$ 是给定当前状态后对第 $m$ 层读数的预测。证明会在四点估计中保持不同时间点分离。

## 时间差的两个估计

记 $L=I-P$。先证
$$
 \|L P^n\|_{3\to3}\le C/(1+n).                                        \tag{4}
$$
给出证明以核对一般跳跃链的情形。对复数 $a,b$，
$$
 \operatorname{Re}\big((\bar a|a|-\bar b|b|)(a-b)\big)
 \ge \tfrac12(|a|+|b|)|a-b|^2,\qquad
 \big|(\bar a|a|-\bar b|b|)(a-b)\big|\le (|a|+|b|)|a-b|^2 .
$$
第一式的差为 $(|a|+|b|)(|a|-|b|)^2/2$。用平稳一步的对称联合律积分，得到
$\operatorname{Re}\int \bar f|f| e^{i\theta} Lf\ge0$ 对一段绝对固定的 $|\theta|\le\theta_0$ 成立。故 $e^{-t e^{i\theta}L}$ 在 $L^3$ 上收缩，直接求作用后范数三次方对 $t$ 的导数即可。$L$ 有界，故在该扇形内围绕 $n\ge1$ 取半径 $cn$ 的圆，由 Cauchy 估计得 $\|Le^{-nL}\|_{3\to3}\le C/n$。

又 $P-e^{-L}=-L^2 B$，其中 $B=\int_0^1(1-s)e^{-sL}\,ds$ 在 $L^3$ 上有界。把 $L(P^n-e^{-nL})$ 逐项作差得到
$$
 -B\sum_{j=0}^{n-1}L^3 P^j e^{-(n-1-j)L}.
$$
和中每个算子的 $L^\infty$ 范数至多为八，$L^2$ 范数至多为 $C n^{-3}$，因为谱参数 $\lambda\in[0,1]$ 满足 $\lambda^j\le e^{-j(1-\lambda)}$。插值得 $L^3$ 范数至多为 $Cn^{-2}$。求和即证 (4)，$n=0$ 时显然。

另设 $(X,Y)$ 取平稳链相隔 $l$ 步的联合律，写
$\delta_l f=f(Y)-f(X)$。对实 $f$，
$$
 \|\delta_l f\|_3^3\le 4 \|f\|_3^2\|(I-P^l)f\|_3 .                    \tag{5}
$$
由 $|a-b|^3\le2(a|a|-b|b|)(a-b)$ 对称积分即得。因此对实 $g,h$ 有
$$
 \|P^l(gh)-(P^lg)(P^lh)\|_{3/2}
 \le 4\|\delta_l g\|_3\|\delta_l h\|_3 .                              \tag{6}
$$
事实上左端是给定 $X$ 后 $g(Y),h(Y)$ 的条件协方差。减去各自条件均值的三范数由条件 Jensen 至多为相应增量三范数的两倍，再用 Hölder。

## 归一化和非负测试

固定任意整数上限 $N$，取
$$
 M=\max_{1\le j\le N}\frac{\|P^j q\|_3}{A(j)} .
$$
只须考虑 $M\ge1$，取达到最大值的 $R$。置
$$
 f_j=P^j q/(M A(R)),\quad j\ge0 .
$$
有 $\|f_R\|_3=1$。记 $a_j=\max(1,(R/(1+j))^\gamma)$。由 (1)、(2) 和 $L^3$ 收缩，
$$
 \|f_j\|_3\le C a_j,\qquad
 \|(I-P^l)f_j\|_3\le C\frac{l}{1+j}a_j,\qquad
 \|\delta_l f_j\|_3\le C\left(\frac{l}{1+j}\right)^{1/3}a_j .         \tag{7}
$$
第二式在 $j$ 的前半段使用第一式，余下时间用 (4) 和望远镜求和，第三式用 (5)。

给定固定 $0<\eta<1/4$，取 $m=\lfloor\eta R\rfloor$。若 $R<2/\eta$，则由 (1)、(2) 有 $M\le C(2/\eta)^\gamma$。以下设 $R\ge2/\eta$，于是 $\eta R/2\le m\le R/4$。定义
$$
 B_R=(I+RL)^{-1}=\sum_{j=0}^\infty c_j P^j,\quad
 c_j=(1+R)^{-1}\big(R/(1+R)\big)^j,\qquad
 v=B_R f_m,\quad h=B_R |v| .
$$
由 $\sum_j c_j a_j\le C$ 得 $\|v\|_3+\|h\|_3\le C$，且 $h\ge0$。
又 $RLh=|v|-h$，故对全部 $l,n\ge0$，
$$
 \|\delta_l(P^n h)\|_3\le C(l/R)^{1/3}.                               \tag{8}
$$
这里先以 $l\|Lh\|_3$ 控制 $(I-P^l)P^nh$，再用 (5)。

关键下界为
$$
 \langle f_m,hv\rangle\ge \tfrac12\|v\|_3^3\ge c>0.                  \tag{9}
$$
确实，$2vLv-L(v^2)=P(v^2)-2vPv+v^2\ge0$ 逐点成立。以 $h$ 乘此式后积分，由可逆性，
$$
 2\langle (I+RL)v,hv\rangle
 \ge \langle v^2,2h+RLh\rangle
 =\langle v^2,h+|v|\rangle .
$$
并且 $f_R=(I+RL)P^{R-m}v$，由 (4) 有 $1=\|f_R\|_3\le C\|v\|_3$。所有常数均与 $\eta$ 无关。

## 将测试移过一层

对任意 $j\ge0$ 令 $k=j+m$。对于整数 $0\le u\le m$ 定义
$$
 F_u=\langle f_u,(P^{m-u}h) f_{m+k-u}\rangle .
$$
两端正是
$$
 F_m=\langle f_m,h f_k\rangle,\qquad
 F_0=\langle P^m(f_0 f_{m+k}),h\rangle .
$$
由 (2) 及 $m+k\ge m$，
$$
 |F_0|\le C M^{-2}\big(A(m)/A(R)\big)^2\le C M^{-2}\eta^{-2\gamma}. \tag{10}
$$
这一步使用的是四个分离层。现在从 $u=0$ 走到一，随后加倍，最后一次截在 $m$。设一步为 $u\to u+l$，则 $l\le1+u$。写
$$
 H=P^{m-u-l}h,\qquad G=f_{m+k-u-l}.
$$
用可逆性，恰有
$$
 F_{u+l}-F_u
    =\langle f_u, P^l(HG)-(P^lH)(P^lG)\rangle .
$$
由 (6)–(8)，并注意 $m+k-u-l\ge k$，
$$
 |F_{u+l}-F_u|
 \le C a_u (l/R)^{1/3}\big(l/(1+k)\big)^{1/3}a_k .
$$
因 $u\le m\le R/4$ 且 $2/3-\gamma>0$，二进求和得到
$$
 |F_m-F_0|
 \le C R^{\gamma-1/3} m^{2/3-\gamma}(1+k)^{-1/3} a_k
 \le C \eta^{2/3-\gamma}
          \left(1+\left(\frac{R}{1+k}\right)^{1/3+\gamma}\right).     \tag{11}
$$
第一步 $u=0,l=1$ 也在此界内。以 $c_j$ 对 $k=j+m$ 求和，括号的平均一致有界，因为 $1/3+\gamma<1$。所以
$$
 c\ \le\ \langle f_m,hv\rangle
 \ \le\ C M^{-2}\eta^{-2\gamma}+C\eta^{2/3-\gamma}.
$$
先取仅依赖 $C_0,\gamma$ 的固定小 $\eta$ 吸收末项，再得 $M\le C$。因 $N$ 任意，(3) 得证。
