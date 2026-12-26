# 两剂量的分离流差与正的齐次平均

**条件推导，待复核。** 用[短窗下幂](ultraviolet.md#结论)同一分支、同一两剂量和单位。记 $K=K_{t_1}-K_{t_2}$ 是完整整数流协方差之差，$\widehat K(k)=F_\Delta(|k|)\Pi(k)$。在正距上用[轴向公式 (4)](../match/pair.md#单键估计传入极限)记
$$
 K(x)=N(r)nn^\mathsf T-U(r)(I-nn^\mathsf T),\qquad
                         r=|x|,\quad n=x/r.
$$
这里的 $N,U$ 都是两剂量之**差**。令 $K_s(x)=s^4 K(sx)$，定义 $K_s(v,w)$ 为平移不变核对两实光滑紧支一形式的双线性读数。因此 $K_s(v,v)=L_v(s)$。下文的齐次结论只用正权尺度平均，不预设逐尺度的共形或缩放极限。

## 结论

存在共同指数
$$
       1<\min(2\gamma,3-y)\le d\le 3-y<2
$$
使每个实光滑紧支有旋 $v$ 均有
$$
                   \liminf_{s\downarrow0}
                      \frac{\log L_v(s)}{\log s}=d.                \tag{1}
$$
$K$ 在原点局部可积，没有残余接触项。对每个 $p<d$，
$$
                     r^4(|N(r)|+|U(r)|)\lesssim_p r^p,
                                 \qquad 0<r\le1.                   \tag{2}
$$
有一串 $r_j\downarrow0$ 在同一距离满足
$$
   \boxed{\quad
        r_j^4 N(r_j)=r_j^{d+o(1)}>0,\qquad
                  \frac{U(r_j)}{N(r_j)}\longrightarrow
                     \frac{2-d}{2}>0 .
         \quad}                                                    \tag{3}
$$
这同时给两种轴向分离流的定量区别，方向均为原先单剂量核的符号。

还可用正权平均同时覆盖全部**互离测试**。存在 $s$ 上的有限正测度 $\lambda_j$，支撑紧含于 $(0,1]$ 且趋于零，及 $c>0$ 使
$$
  \int s^{-d}K_s\,d\lambda_j(s)
      \longrightarrow K_*(x)=
        c\,r^{d-4}\left(nn^\mathsf T-\frac{2-d}{2}
                                      (I-nn^\mathsf T)\right)
              \quad\text{于 }\mathcal S',                          \tag{4}
$$
且对每个 $\epsilon>0$ 有 $\int s^\epsilon\,d\lambda_j(s)\to0$。因此对任意一对互离窗，只要 $K_*(v,w)>0$，则
$$
         \liminf_{s\downarrow0}
              \frac{\log [K_s(v,w)]_+}{\log s}=d,                   \tag{5}
$$
以零读数在此比值中为正无穷。负号同理。例子是沿法向相隔一单位的任意两个足够小的非负非零窗，取同法向分量得正，取同切向分量得负。这里没有保证每个尺度上有给定符号。

## 用一枚方差测全部低频

固定实光滑紧支 $v_0=\varphi e_1$，取径向 $\varphi$ 使 $\widehat\varphi$ 在单位球上有正下界。置 $A(t)=L_{v_0}(e^{-t})$，先用此窗定义 (1) 的 $d$。[短窗下幂](ultraviolet.md#结论)给出所写区间。任一 $p<d$ 有 $A(t)\le C_p e^{-pt}$ 于 $t\ge0$。

因 $\widehat{K_s}(k)=sF_\Delta(|k|/s)\Pi(k)$ 在每频正半定，由径向积分及换元
$$
      \int_{|k|\le W} s F_\Delta(|k|/s)\,dk
                       \lesssim W^4 A(t+\log W),
                      \qquad s=e^{-t},\quad W>0 .                  \tag{6}
$$
故 $e^{pt}K_{e^{-t}}$ 在 $\mathcal S'$ 有界。还可在固定紧环上插值到逐点。确实 (6) 分环给
$$
      |\langle K_s,\chi\rangle|\le C_p s^p
                   \max_{|\alpha|\le6}\|\partial^\alpha\chi\|_1
$$
对 $1<p<d$ 成立。另一方面，正距核任意固定阶导数在 $1/4\le |x|\le4$ 上为 $O_m(s^{-1})$，直接用每个剂量的轴向公式和 $\int(1+M^2)^{-1}d\rho_t<\infty$。用半径 $s^\eta$ 的光滑核卷积，取前 $m-1$ 阶正次矩为零，$1/2\le |x|\le2$ 上的上界成为
$$
                     C s^{p-6\eta}+C_m s^{m\eta-1}.
$$
先取小 $\eta>0$，再取大 $m$，即得 (2)。于是正距部分按通常积分延到原点后仍有 $K_s=O(s^p)$ 于每个紧集上的分布意义。两份延拓的差支在原点，只能是 delta 和有限阶导数的线性组合，缩放后各次幂为 $s^{1-k}$，由 $p>1$ 全消失。

## 对数尺度上的齐次平均

下面构造 (4) 的正测度。取 $\epsilon_j=j^{-3}$，$b_j=d+\epsilon_j$。对 $T\ge j$ 记
$$
            Z_j(T)=\int_j^T e^{b_j t} A(t)\,dt .
$$
每个固定 $j$ 足够大时，$Z_j(T)\to\infty$。否则令 $R(t)=e^{-t}\int_{|k|\le1}F_\Delta(e^t |k|)\,dk$，由 (6) 有 $R(t)\lesssim A(t)$。$e^{4t}R(t)$ 不减，故从 $t$ 往右积分一单位可得 $R(t)\lesssim_j e^{-b_jt}$。这又将 (6) 左边控制为 $C_j W^{4-b_j} e^{-b_jt}$，$W\ge1$，对 $v_0$ 求和得 $A(t)\lesssim_j e^{-b_jt}$，矛盾。

取 $T'_j\ge 2j$ 足够大使 $Z_j(T'_j)\ge j(1+Z_j(3j))$。在 $T\ge T'_j$ 上让 $e^{-3\epsilon_j T} Z_j(T)$ 取最大，记一点为 $T^*_j$，存在性由 $A(t)\lesssim_j e^{-(d-\epsilon_j)t}$。置 $T_j=T_j^*+j$，于是
$$
 \begin{aligned}
   & Z_j(T_j)\ge j(1+Z_j(3j)),\\
   & Z_j(T_j+a)\le e^{3\epsilon_j(j+a)} Z_j(T_j-j),
                                                  \qquad a\ge-j .
 \end{aligned}                                                     \tag{7}
$$
用 $s=e^{-t}$，取 $\lambda_j$ 为
$$
              \frac{1_{[j,T_j]}(t)e^{\epsilon_j t}\,dt}{Z_j(T_j)}
$$
的像。于是所写的正次矩均趋零，且 (4) 左端 $B_j$ 必有 $B_j(v_0,v_0)=1$。

由 (6)、(7)，在 $|k|\le W$ 上 $\widehat B_j$ 的迹质量至多为
$$
      C W^{4-b_j}
            \frac{Z_j(T_j+\log W)}{Z_j(T_j)}
                           \lesssim W^5,\qquad W\ge1 .
$$
因此可再取极限。对任一固定实 $a$，将 $B_j$ 换成 $e^{da}(B_j)_{e^{-a}}$，积分区间换为 $[j+a,T_j+a]$，只多公因子 $e^{-\epsilon_j a}$。上端固定厚度的差在每个固定频率球上趋零，由 (6) 平移 $\log W$ 再用 (7) 即得。下端也一样，对 $t<j$ 的一小段可在 (6) 取较大固定 $W$ 使 $t+\log W\ge j$，再用 (7) 第一式。两份全体在大球上有共同多项式控制，故任一极限 $B$ 满足
$$
                   B_s=s^d B,\qquad B(v_0,v_0)=1 .
$$

由正半定、横向性、齐次性和 $O(3)$ 协变，$\widehat B=c' |k|^{1-d}\Pi(k)$，$c'>0$。具体在正半径上按球面分解，球面稳定子迫使矩阵为横向投影的倍数，径向测度由齐次性唯一决定。原点原子因齐次幂不合而消失。逆变换的迹为正数乘 $r^{d-4}$，将 $|k|^{1-d}$ 写成高斯核正积分即可。再用无散条件 $rN'+2(N+U)=0$ 得 (4) 的系数，$c>0$ 来自 $d>1$。此极限由归一唯一指定。

任何有旋 $v$ 均有 $K_*(v,v)>0$。若一对正号测试的读数其正部为 $O(s^{d+\epsilon})$，由 $\lambda_j$ 的正次矩性质，极限至多为零。因此结合 (6) 得 (1)、(5)。

## 同一距离的两个符号

对 $t\ge0$ 写 $H(t)=e^{-4t}N(e^{-t})$。在 (4) 用法向分量沿球面测试，再取非负、非零且支撑在半径 $(1,2)$ 的径向窗，可知任意 $\epsilon>0$ 都有
$$
                        \sup_{t\ge0} e^{(d+\epsilon)t}H(t)=\infty .
$$
取 $\epsilon\downarrow0$，在正半轴上最大化
$$
              e^{(d+\epsilon)t-2\epsilon(t-T)_+}H(t).
$$
由 (2) 在正最大值时可以取到。令 $T$ 足够大使最大值至少 $1/\epsilon$。取最大点 $t_\epsilon$，则 $t_\epsilon\to\infty$，$H(t_\epsilon)=e^{-(d+o(1))t_\epsilon}>0$，且 $-H'/H$ 在该点属于 $[d-\epsilon,d+\epsilon]$，包含折点情形。最后由无散条件
$$
                       e^{-4t}U(e^{-t})=H(t)+H'(t)/2 ,
$$
得到 (3)。
