# 任意曲率下高斯观测的端角灵敏度

**有限图推导，待复核。** 在[共同转动](reflection.md)的任意有限零场自由铁磁 XY 多重图上取两枚不同端点。无须预设曲率有界，也无须临界性。允许两端间有直接边。取
$$
        T=\mathcal T_E,\qquad L=1+\sqrt T .
$$
以 $P_D(t)$ 表单角实验中指定端差 $X\cdot\delta=t$ 时 $W_D$ 的律。以 $Q_D(t,b)$ 表双角实验中指定 $A=b+t,\ B=b$ 时 $Z_D$ 的律。所有条件律均按有限角积分的连续版本。$d$ 表总变差距离，角位移按实代表写出。

## 结论

存在一张只依赖子图的非负表 $e_D$，对所有 $w_D\ge0$ 满足
$$
        \sum_{D\ni j}w_D\le 1\quad(j\in E)
           \quad\Longrightarrow\quad
                   \sum_D w_D e_D^2\le C                             \tag{1}
$$
且对每一固定 $K\ge1$ 成立以下诸式。若 $|t|\le\min(1/2,K/L)$，$b$ 任意，则
$$
 \begin{aligned}
  d(P_D(t),P_D(-t))&\le C_K e_D\min(1,L|t|),\\
  d(Q_D(t,b),Q_D(t,b+u))
          &\le C_K\big[e_D+\sqrt{L|u|e_D}\big]\quad(|u|\le K/L).
 \end{aligned}                                                       \tag{2}
$$
对齐处另有
$$
   \boxed{\quad
      d(Q_D(0,b),Q_D(0,b+u))\le C L |u|e_D
                 \qquad(b,u\in\mathbb R).
          \quad}                                                     \tag{3}
$$
因此若随机观测边集 $\mathscr D$ 与实验独立，各边入选概率至多 $\rho$，则在所列端角范围内，单角反号和双角共同平移的总变差的**上确界的均值**分别为 $O_K(\rho^{1/2})$ 和 $O_K(\rho^{1/4})$。在 $t=0$ 处，$|u|\le K/L$ 时共同平移的上界也改为 $O_K(\rho^{1/2})$，且可先除以 $L|u|$ 再取上确界。常数一致于图和 $T$。

## 同一张端荷表

用 $p_k$ 表[两端固定同向的净荷概率](current.md#条件特征函数)，$\phi(t)=\sum_k p_k e^{\mathrm i k t}$。记 $q(t)=\phi(t)/p_0$ 为自由端差密度，相对于圆上的 Haar 概率。于是 $p_k/p_0=C_E(kX)$。有
$$
 \begin{gathered}
       p_0\asymp L^{-1},\qquad
       C_E(kX)\le C e^{-|k|/L},\qquad
                 1-C_E(kX)\le C k^2/L^2,\\
       q(t)\ge c_K L\qquad (|t|\le\min(1,2K/L)).
 \end{gathered}                                                      \tag{4}
$$
说明指数上界中的前因子。按[相对角零点乘积 (3)](../../lee/phase/angle.md#相对转角的零点)，$\phi$ 是 $1-p+p\cos t$、$0\le p\le1/2$ 的有限乘积的局部一致极限，各 $p$ 的和趋于 $T$。直接边的归一因子 $e^{J(\cos t-1)}$ 也能如此逼近。实轴上上盖 $e^{-T(1-\cos t)}$，在 $|t|\le1$ 下盖 $e^{-C T t^2}$。积分即得 $p_0$ 与 $q$ 的下界，且端差二次矩至多 $C/L^2$，用 $1-\cos(kt)\le k^2t^2/2$ 即得第三项。

再在每份有限乘积中按 $e^{k/L}$ 倾斜净荷，归一化代价至多 $e^{(\cosh(1/L)-1)\sum p}$。每个因子对应取值 $0,\pm1$ 的独立变量。倾斜后其零点质量仍至少为绝对常数，正负一质量之和至少为 $c p$。故其特征函数的模至多 $e^{-cp(1-\cos t)}$，由两独立样本的差取余弦即得。相乘积分，送有限乘积极限，得 $p_k e^{k/L}\le C/L$。用净荷反号对称性即得 (4)。

## 打包与指定角

沿用[全部正弦](reflection.md#记号和结论)的 $S_k(D)$。对每阶有
$$
       \sum_D w_D S_k(D)
                 \le 2\min(C_E(kX),1-C_E(kX)).
                                                                    \tag{5}
$$
确实[正弦打包证明](sine.md#无需角曲率上界的估计)右端是 $4E h^2$。在那里用 $kX$ 代替 $X$，按 $W$ 条件期望有
$$
       2E h^2=E[|m|^2(1-\operatorname{Re}m)]
                 =E_\rho[|g_k|^2(1-|g_k|^2)] .
$$
最后一次等号用[转去一份角](posterior.md#三个磁矩)，$\rho$ 在该式中为双角实验的全观测律，$g_k$ 为相应后验 $kX$ 荷矩。由 $E_\rho|g_k|^2=C_E(kX)$ 得 (5)。取
$$
             e_D=L^{-1}\sum_{k\ge1}(1+k/L)\sqrt{S_k(D)}.
$$
在带 $w_D$ 权的二阶范数用三角不等式，代入 (4)–(5)，得到 (1)。

记单角实验的后验端差密度为 $q_D$。指定 $t$ 后读数律对原读数律的密度为 $q_D(t)/q(t)$。$q$ 为偶函数，故
$$
 \begin{aligned}
      d(P_D(t),P_D(-t))
         &\le \frac{2}{q(t)}
              \sum_{k\ge1}|\sin(kt)|\sqrt{S_k(D)}\\
         &\le C_K e_D\min(1,L|t|)
                 \qquad(|t|\le\min(1,2K/L)).
 \end{aligned}
$$
同时在此范围内有
$$
                   d(P_D(t),P_D(t'))\le C_K L |t-t'| .
                                                                    \tag{6}
$$
为见此式，对整密度 Fourier 展开，$k$ 阶条件矩的绝对值的均值至多 $\sqrt{C_E(kX)}$，由条件 Jensen 及[同图单角实验](posterior.md#三个磁矩)。所以 $E\|q'_D\|_\infty\le C L^2$，亦有 $\|q'\|_\infty\le C L^2$。在比值用 (4) 及 $E q_D(t)=q(t)$ 即得 (6)。

## 两次反射及相邻角差

给定 $t,b$，将 $P_D(t)$ 的读数按独立的 $\beta$ 在 $B=b$ 下的条件 Haar 律转回，恰得 $Q_D(t,b)$。所以
$$
       d(Q_D(t,b),Q_D(-t,b))\le d(P_D(t),P_D(-t)).
$$
交换两份角，$Q_D(-t,b)=Q_D(t,b-t)$，再用一次相同反射便能沿同一方向继续移位。特别对任意整数 $n$，
$$
     d(Q_D(t,b),Q_D(t,b+n t))
                        \le C_K |n| e_D\min(1,L|t|).               \tag{7}
$$
(6) 也给 $b$ 不动、只改 $t$ 时的同一上界 $C_K L |t-t'|$。

取正整数 $n$ 足够大使 $t'=t-u/n$ 落在 (6) 的适用范围。先沿 $t$ 平移 $nt$，更换角差，再沿 $t'$ 平移 $-nt'$，最后恢复角差。于是
$$
    d(Q_D(t,b),Q_D(t,b+u))
       \le C_K\left[n e_D\{\min(1,L|t|)+\min(1,L|t'|)\}
                            + L|u|/n\right].
$$
在 $|u|\le K/L$ 时可取 $n\ge 2K$ 保证适用，把 $\sqrt{L|u|/e_D}$ 向上取整并与 $\lceil2K\rceil$ 取大，得 (2)。$e_D=0$ 时送 $n\to\infty$。若 $t=0$，则不限制 $u$，固定 $K=1$ 送 $n\to\infty$ 即得 (3)。随机边集的推论是将 (1) 用于 $w_D=\Pr(\mathscr D=D)/\rho$ 后取期望。$\rho=0$ 时空观测平凡。
